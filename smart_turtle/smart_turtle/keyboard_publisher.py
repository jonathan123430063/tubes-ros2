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
