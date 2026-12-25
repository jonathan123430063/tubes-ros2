---
title: 3. Langkah Pembuatan
nav_order: 4
has_children: true
permalink: /langkah/
---

# Langkah Pembuatan

Bagian ini menjelaskan pembuatan sistem dari awal sampai bisa dijalankan. Urutannya begini:

1. [Instal ROS 2]({{ "/langkah/instal-ros2/" | relative_url }}): memasang WSL 2, Ubuntu 24.04, dan ROS 2 Jazzy.
2. [Menyiapkan *package*]({{ "/langkah/siapkan-package/" | relative_url }}): membuat *workspace* dan kerangka *package* `smart_turtle`.
3. [Membuat *node*]({{ "/langkah/buat-node/" | relative_url }}): menulis `keyboard_publisher` dan `turtle_controller`.
4. [Menjalankan *node*]({{ "/langkah/jalankan-node/" | relative_url }}): membuka *turtlesim* dan kedua *node*, lalu mencoba tombolnya.

## Perangkat keras

Sistem ini tidak memerlukan rangkaian atau komponen tambahan. Perangkat keras yang dipakai hanya laptop dan *keyboard* bawaannya sebagai perangkat masukan, sedangkan layar laptop menjadi perangkat keluaran lewat jendela *turtlesim*. Tidak ada kabel, mikrokontroler, atau sensor yang perlu dirakit.

## Perangkat lunak

| Perangkat lunak | Kegunaan |
|---|---|
| WSL 2 dan Ubuntu 24.04 | Lingkungan Linux di dalam Windows |
| ROS 2 Jazzy (`ros-jazzy-desktop`) | Kerangka kerja, `turtlesim`, dan `rqt_graph` |
| `ros-dev-tools` | Alat pengembangan, termasuk `colcon` untuk *build* |
| `tree` | Menampilkan struktur folder untuk dokumentasi |
