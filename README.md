# Tubes Robotika Medis: Kontrol Turtlesim dengan Keyboard (ROS 2 Jazzy)

**Dokumentasi online:** https://jonathan123430063.github.io/tubes-ros2/

Tugas Besar Robotika Medis, Teknik Biomedis ITERA.

| Nama | NIM |
|---|---|
| Jonathan Gilbert Ry | 123430063 |
| Wangga Firza Illahi Fasya | 123430029 |
| Rendi Prayoga | 123430127 |

Package ROS 2 `smart_turtle` berisi dua node yang saling berkirim data lewat topik:

| Node | Peran | Topik |
|---|---|---|
| `keyboard_publisher` | Membaca tombol keyboard, lalu mem-*publish* perintah | `keyboard_command` (`std_msgs/String`) |
| `turtle_controller` | Menerima perintah, menerapkan logika kecepatan dan batas dinding, lalu menggerakkan kura-kura | `turtle1/cmd_vel` (`geometry_msgs/Twist`) |

Perangkat masukan adalah keyboard, perangkat keluaran adalah layar *turtlesim*.

## Menjalankan

```bash
cp -r smart_turtle ~/ros2_ws/src/
cd ~/ros2_ws
colcon build --packages-select smart_turtle
source install/setup.bash
```

Buka tiga terminal, masing-masing dengan `source ~/ros2_ws/install/setup.bash`:

```bash
ros2 run turtlesim turtlesim_node          # terminal 1
ros2 run smart_turtle turtle_controller    # terminal 2
ros2 run smart_turtle keyboard_publisher   # terminal 3 (harus aktif saat menekan tombol)
```

Tombol: `W`/`S` maju/mundur, `A`/`D` belok, spasi berhenti, `1`/`2`/`3` kecepatan, `Q` keluar.

Dokumentasi lengkap (langkah instalasi, struktur folder, RQT graph, kendala dan solusi) ada di situs: https://jonathan123430063.github.io/tubes-ros2/
