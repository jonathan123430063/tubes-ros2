---
title: 3.2 Menyiapkan Package
parent: 3. Langkah Pembuatan
nav_order: 2
---
# Menyiapkan Workspace dan Package

## Membuat workspace

*Workspace* adalah folder tempat semua *package* ROS 2 dikumpulkan dan dibangun. Semua perintah di halaman ini dijalankan di terminal Ubuntu.

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
```

## Membuat kerangka package

```bash
ros2 pkg create smart_turtle --build-type ament_python --license MIT --node-name keyboard_publisher --dependencies rclpy std_msgs geometry_msgs turtlesim
```

| Opsi | Arti |
|---|---|
| `smart_turtle` | Nama *package* |
| `--build-type ament_python` | *Package* ditulis dengan Python |
| `--license MIT` | Lisensi yang dicantumkan di `package.xml` dan `setup.py` |
| `--node-name keyboard_publisher` | Membuat berkas awal `keyboard_publisher.py` dan mendaftarkannya sebagai perintah |
| `--dependencies ...` | Pustaka yang dipakai: `rclpy` (klien Python ROS 2), `std_msgs` (pesan teks), `geometry_msgs` (pesan `Twist`), dan `turtlesim` (pesan `Pose`) |

Perintah ini juga membuat folder `test/` berisi pengujian gaya penulisan bawaan. Folder itu tidak kami pakai, sehingga tidak muncul di struktur akhir pada [bagian 4]({{ "/struktur-folder/" | relative_url }}).

## Berkas konfigurasi

`package.xml` mendeskripsikan *package* dan ketergantungannya:

```xml
<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>smart_turtle</name>
  <version>0.1.0</version>
    <description>Kontrol kura-kura turtlesim lewat keyboard memakai dua node ROS 2: publisher keyboard dan subscriber pengendali.</description>
  <maintainer email="email@example.com">Kelompok Tubes Robotika Medis</maintainer>
  <license>MIT</license>

  <depend>rclpy</depend>
  <depend>std_msgs</depend>
  <depend>geometry_msgs</depend>
  <depend>turtlesim</depend>

  <export>
    <build_type>ament_python</build_type>
  </export>
</package>
```

`setup.py` mendaftarkan dua perintah yang bisa dijalankan dengan `ros2 run`. Bagian yang kami ubah dari hasil bawaan adalah `entry_points`:

```python
entry_points={
    'console_scripts': [
        'keyboard_publisher = smart_turtle.keyboard_publisher:main',
        'turtle_controller = smart_turtle.turtle_controller:main',
    ],
},
```

Baris pertama sudah dibuat oleh opsi `--node-name`. Baris kedua kami tambahkan sendiri untuk *node* `turtle_controller`, yang berkasnya dibuat di [langkah berikutnya]({{ "/langkah/buat-node/" | relative_url }}).

`setup.cfg` memastikan perintahnya terpasang di tempat yang dicari `ros2 run`:

```ini
[develop]
script_dir=$base/lib/smart_turtle
[install]
install_scripts=$base/lib/smart_turtle
```

## Membangun package

Setelah kedua berkas *node* ada, bangun *package*-nya:

```bash
cd ~/ros2_ws
colcon build --packages-select smart_turtle
source install/setup.bash
```

*Build* yang berhasil diakhiri dengan baris `Finished <<< smart_turtle` dan `Summary: 1 package finished`. Periksa bahwa kedua perintah terdaftar:

```bash
ros2 pkg executables smart_turtle
```

Keluarannya memuat `smart_turtle keyboard_publisher` dan `smart_turtle turtle_controller`.

Supaya terminal baru langsung mengenal *package* ini, tambahkan ke `~/.bashrc`:

```bash
echo "source ~/ros2_ws/install/setup.bash" >> ~/.bashrc
```

Setiap kali kode diubah, jalankan lagi `colcon build --packages-select smart_turtle` lalu `source install/setup.bash` di terminal yang sedang dipakai.
