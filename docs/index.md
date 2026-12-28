---
title: Beranda
nav_order: 1
---

# Smart Turtle
{: .fs-9 }

Mengendalikan kura-kura di *turtlesim* dengan *keyboard*, memakai dua *node* ROS 2 Jazzy yang saling berkirim data lewat topik.
{: .fs-6 .fw-300 }

[Mulai dari langkah pembuatan]({{ "/langkah/" | relative_url }}){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Lihat RQT graph]({{ "/rqt-graph/" | relative_url }}){: .btn .fs-5 .mb-4 .mb-md-0 }

---

## Ringkasan

Smart Turtle adalah tugas besar mata kuliah Robotika Medis. Sistemnya kecil, tetapi memuat pola yang sama dengan sistem robotik sungguhan: ada perangkat masukan, ada pengolahan, dan ada perangkat keluaran, semuanya dihubungkan oleh ROS 2.

Pengguna menekan tombol *keyboard*. *Node* pertama (`keyboard_publisher`) membaca tombol itu dan menerbitkannya sebagai perintah. *Node* kedua (`turtle_controller`) menerima perintah, menentukan kecepatan, memeriksa posisi kura-kura, lalu menggerakkannya di layar *turtlesim*. Kalau kura-kura terlalu dekat dengan dinding, *node* kedua menghentikannya sendiri.

```
Keyboard --> keyboard_publisher --[keyboard_command]--> turtle_controller --[turtle1/cmd_vel]--> turtlesim (layar)
```

## Isi dokumentasi

| Bagian | Isi |
|---|---|
| [1. Profil Kelompok]({{ "/profil/" | relative_url }}) | Anggota dan mata kuliah |
| [2. Pendahuluan]({{ "/pendahuluan/" | relative_url }}) | Latar belakang, tujuan, dan kesesuaian dengan spesifikasi tugas |
| [3. Langkah Pembuatan]({{ "/langkah/" | relative_url }}) | Instalasi ROS 2, menyiapkan *package*, membuat *node*, menjalankan *node* |
| [4. Struktur Folder]({{ "/struktur-folder/" | relative_url }}) | *Screenshot* pohon folder *package* |
| [5. RQT Graph]({{ "/rqt-graph/" | relative_url }}) | *Screenshot* RQT *graph* dengan kedua *node* berjalan |
| [Hasil Uji dan Keterbatasan]({{ "/pengujian/" | relative_url }}) | Hasil pengujian tombol dan batas dinding, serta keterbatasan sistem |
| [6. Kendala dan Solusi]({{ "/kendala/" | relative_url }}) | Masalah yang kami temui selama pengerjaan dan cara mengatasinya |

## Lingkungan yang dipakai

| Komponen | Versi |
|---|---|
| Sistem operasi | Windows 11 dengan WSL 2 |
| Distribusi Linux | Ubuntu 24.04 |
| ROS 2 | Jazzy Jalisco |
| Bahasa | Python 3 (`rclpy`) |
| Perangkat keras | Laptop dan *keyboard* bawaan, tanpa komponen tambahan |

## Hasil

![RQT graph yang menampilkan tiga node dan tiga topik]({{ "/assets/images/rqt-graph.png" | relative_url }})

*RQT graph saat sistem berjalan: dua node buatan kami dan turtlesim.*
