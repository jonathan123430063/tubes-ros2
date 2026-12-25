---
title: 4. Struktur Folder
nav_order: 5
---

# Struktur Folder Package

Pasang paket `tree` terlebih dahulu dengan perintah berikut di terminal Ubuntu, cukup sekali saja:

```bash
sudo apt install -y tree
```

Gambar berikut adalah hasil perintah `tree` pada folder *package*:

```bash
tree -I '__pycache__' ~/ros2_ws/src/smart_turtle
```

![Struktur folder package smart_turtle]({{ "/assets/images/struktur-folder.png" | relative_url }})

*Pohon folder package smart_turtle: 3 folder dan 7 berkas.*

## Fungsi tiap berkas

| Berkas | Fungsi |
|---|---|
| `package.xml` | Nama, versi, lisensi, dan ketergantungan *package* |
| `setup.py` | Skrip pemasangan Python. Bagian `entry_points` mendaftarkan dua perintah `ros2 run` |
| `setup.cfg` | Menentukan tempat pemasangan perintah supaya ditemukan oleh `ros2 run` |
| `resource/smart_turtle` | Berkas penanda kosong agar ROS 2 mengenali *package* ini |
| `smart_turtle/__init__.py` | Berkas kosong yang menjadikan folder `smart_turtle` modul Python |
| `smart_turtle/keyboard_publisher.py` | Kode *node* *publisher* |
| `smart_turtle/turtle_controller.py` | Kode *node* *subscriber* |

## Struktur repositori

Seluruh proyek, termasuk situs dokumentasi ini, disimpan dalam satu repositori:

```
tubes-ros2/
├── README.md
├── smart_turtle/        <- package ROS 2 (gambar di atas)
├── docs/                <- sumber situs dokumentasi (Jekyll, Just the Docs)
└── .github/workflows/   <- penerbitan otomatis ke GitHub Pages
```
