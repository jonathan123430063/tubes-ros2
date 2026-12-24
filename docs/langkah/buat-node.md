---
title: 3.3 Membuat Node
parent: 3. Langkah Pembuatan
nav_order: 3
---
# Membuat Node

Package ini berisi dua *node* yang berkomunikasi lewat satu topik. Berkas kodenya ada di folder `~/ros2_ws/src/smart_turtle/smart_turtle/`.

## Rancangan

| *Node* | Peran | Menerbitkan | Berlangganan |
|---|---|---|---|
| `keyboard_publisher` | *Publisher*, membaca keyboard | `keyboard_command` (`std_msgs/String`) | tidak ada |
| `turtle_controller` | *Subscriber*, pengendali kura-kura | `turtle1/cmd_vel` (`geometry_msgs/Twist`) | `keyboard_command` dan `turtle1/pose` (`turtlesim/Pose`) |

Ada satu keputusan rancangan yang perlu dijelaskan. `keyboard_publisher` tidak langsung mengirim kecepatan ke kura-kura. Ia hanya menerbitkan nama perintah seperti `maju` atau `kiri`, dan seluruh keputusan gerak diambil oleh `turtle_controller`. Dengan begitu perangkat masukan bisa diganti, misalnya dengan joystick atau sensor, tanpa mengubah logika pengendali.

## Node keyboard_publisher

Berkas `keyboard_publisher.py` bekerja dalam empat tahap:

1. Mengubah terminal ke mode *cbreak* dengan `tty.setcbreak`, sehingga tombol terbaca seketika tanpa menunggu Enter. Pengaturan lama disimpan dan dipulihkan saat *node* berhenti.
2. Sebuah *timer* berjalan tiap 0,02 detik. Di dalamnya `select` memeriksa apakah ada tombol yang ditekan, lalu `os.read` mengambilnya.
3. Ekspresi reguler `\x1b\[[A-D]|.` memisahkan tombol panah, yang dikirim terminal sebagai urutan tiga karakter, dari tombol biasa.
4. Tiap tombol dicocokkan dengan kamus `PETA_TOMBOL`. Kalau dikenali, namanya diterbitkan ke `keyboard_command` dan dicatat di log.

Tombol `Q` menghentikan *node*. Ctrl + C juga bisa dipakai, dan terminalnya tetap dipulihkan.

<details markdown="1">
<summary>Kode lengkap keyboard_publisher.py</summary>

```python
import os
import re
import select
import sys
import termios
import tty

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

PETA_TOMBOL = {
    'w': 'maju', '\x1b[A': 'maju',
    's': 'mundur', '\x1b[B': 'mundur',
    'a': 'kiri', '\x1b[D': 'kiri',
    'd': 'kanan', '\x1b[C': 'kanan',
    ' ': 'berhenti',
    '1': 'lambat', '2': 'normal', '3': 'cepat',
}

POLA_TOMBOL = re.compile(r'\x1b\[[A-D]|.', re.DOTALL)

BANTUAN = (
    'Kontrol keyboard:\n'
    '  W / panah atas   : maju\n'
    '  S / panah bawah  : mundur\n'
    '  A / panah kiri   : belok kiri\n'
    '  D / panah kanan  : belok kanan\n'
    '  Spasi            : berhenti\n'
    '  1 / 2 / 3        : kecepatan lambat / normal / cepat\n'
    '  Q                : keluar\n'
)


class KeyboardPublisher(Node):
    def __init__(self):
        super().__init__('keyboard_publisher')
        self.pub = self.create_publisher(String, 'keyboard_command', 10)
        self.fd = sys.stdin.fileno()
        self.pengaturan_lama = termios.tcgetattr(self.fd)
        tty.setcbreak(self.fd)
        self.timer = self.create_timer(0.02, self.baca_tombol)
        print(BANTUAN)

    def baca_tombol(self):
        if not select.select([sys.stdin], [], [], 0)[0]:
            return
        data = os.read(self.fd, 32).decode(errors='ignore')
        for tombol in POLA_TOMBOL.findall(data):
            if tombol.lower() == 'q':
                self.get_logger().info('Keluar dari kontrol keyboard')
                rclpy.shutdown()
                return
            perintah = PETA_TOMBOL.get(tombol if len(tombol) > 1 else tombol.lower())
            if perintah is None:
                continue
            pesan = String()
            pesan.data = perintah
            self.pub.publish(pesan)
            self.get_logger().info(f'Kirim perintah: {perintah}')

    def pulihkan_terminal(self):
        termios.tcsetattr(self.fd, termios.TCSADRAIN, self.pengaturan_lama)


def main(args=None):
    if not sys.stdin.isatty():
        print('Node ini harus dijalankan langsung di terminal interaktif.')
        return
    rclpy.init(args=args)
    node = KeyboardPublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.pulihkan_terminal()
        node.destroy_node()
        rclpy.try_shutdown()
```

</details>

## Node turtle_controller

Berkas `turtle_controller.py` menyimpan keadaan gerak (maju, mundur, atau diam, dan arah belok) lalu mengirimkannya ke kura-kura sepuluh kali per detik.

| Perintah | Efek |
|---|---|
| `maju`, `mundur`, `berhenti` | Mengatur arah gerak lurus. Gerak berlanjut sampai ada perintah `berhenti` |
| `kiri`, `kanan` | Memutar kura-kura selama 0,3 detik tiap perintah. Menahan tombol berarti terus berputar |
| `lambat`, `normal`, `cepat` | Mengganti mode kecepatan |

Tiga mode kecepatan memakai nilai berikut:

| Mode | Kecepatan lurus | Kecepatan putar |
|---|---|---|
| `lambat` | 0,8 | 0,8 |
| `normal` | 1,5 | 1,5 |
| `cepat` | 2,5 | 2,0 |

Bagian yang membuat sistem ini "cerdas" adalah penjaga dinding. *Node* ini berlangganan `turtle1/pose` untuk mengetahui posisi dan arah hadap kura-kura. Arena *turtlesim* berukuran sekitar 11,09 satuan, dan kalau kura-kura berada kurang dari 1 satuan dari tepi sambil bergerak ke arah tepi itu, kecepatan lurusnya dibuat nol dan log memberi peringatan. Pemeriksaan memakai arah gerak (dari sudut `theta`), jadi kura-kura yang menghadap menjauh dari dinding tetap boleh berjalan, dan ia selalu bisa berputar di tempat.

<details markdown="1">
<summary>Kode lengkap turtle_controller.py</summary>

```python
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
from turtlesim.msg import Pose

LEBAR_ARENA = 11.0889
MARGIN_AMAN = 1.0
DURASI_BELOK = 0.3
MODE_KECEPATAN = {
    'lambat': (0.8, 0.8),
    'normal': (1.5, 1.5),
    'cepat': (2.5, 2.0),
}


class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.create_subscription(String, 'keyboard_command', self.terima_perintah, 10)
        self.create_subscription(Pose, 'turtle1/pose', self.terima_pose, 10)
        self.pub_cmd = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.kirim_perintah)
        self.mode = 'normal'
        self.arah_maju = 0.0
        self.arah_belok = 0.0
        self.belok_sampai = 0.0
        self.pose = None

    def terima_pose(self, pesan):
        self.pose = pesan

    def terima_perintah(self, pesan):
        perintah = pesan.data
        self.get_logger().info(f'Perintah diterima: {perintah}')
        if perintah == 'maju':
            self.arah_maju = 1.0
        elif perintah == 'mundur':
            self.arah_maju = -1.0
        elif perintah == 'berhenti':
            self.arah_maju = 0.0
        elif perintah in ('kiri', 'kanan'):
            self.arah_belok = 1.0 if perintah == 'kiri' else -1.0
            self.belok_sampai = time.monotonic() + DURASI_BELOK
        elif perintah in MODE_KECEPATAN:
            self.mode = perintah
            self.get_logger().info(f'Mode kecepatan: {perintah}')

    def terlalu_dekat_dinding(self):
        if self.pose is None or self.arah_maju == 0.0:
            return False
        gerak_x = self.arah_maju * math.cos(self.pose.theta)
        gerak_y = self.arah_maju * math.sin(self.pose.theta)
        x, y = self.pose.x, self.pose.y
        if x < MARGIN_AMAN and gerak_x < 0:
            return True
        if x > LEBAR_ARENA - MARGIN_AMAN and gerak_x > 0:
            return True
        if y < MARGIN_AMAN and gerak_y < 0:
            return True
        if y > LEBAR_ARENA - MARGIN_AMAN and gerak_y > 0:
            return True
        return False

    def kirim_perintah(self):
        kecepatan, putaran = MODE_KECEPATAN[self.mode]
        if self.terlalu_dekat_dinding():
            self.arah_maju = 0.0
            self.get_logger().warn('Dekat dinding, kura-kura berhenti otomatis')
        pesan = Twist()
        pesan.linear.x = self.arah_maju * kecepatan
        if time.monotonic() < self.belok_sampai:
            pesan.angular.z = self.arah_belok * putaran
        self.pub_cmd.publish(pesan)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
```

</details>

## Mendaftarkan dan membangun

Pastikan `setup.py` memuat kedua baris `entry_points` seperti di [halaman sebelumnya]({{ "/langkah/siapkan-package/" | relative_url }}), lalu bangun ulang:

```bash
cd ~/ros2_ws
colcon build --packages-select smart_turtle
source install/setup.bash
```
