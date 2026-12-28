---
title: Hasil Uji dan Keterbatasan
nav_order: 6.5
---

# Hasil Uji dan Keterbatasan

## Hasil uji

Data berasal dari *log* `keyboard_publisher` (perintah dikirim) dan `turtle_controller` (perintah diterima) pada tiga sesi pengujian. Tabel pertama memuat sesi 1 dan 2, yang menurut penguji memakai tombol WASD dan panah. Sesi 3 ditampilkan terpisah. Angka "kali" pada baris perintah menunjukkan berapa kali perintah dikirim, dan semuanya tercatat diterima. *Log* tidak merekam gerak kura-kura. Tombol huruf dan panah menghasilkan *log* yang sama, sehingga digabung dalam satu baris.

| Input | Yang diharapkan | Hasil teramati | Status |
|---|---|---|---|
| `W` atau panah atas | Kura-kura terus maju | `[INFO] [1798428559.101086257] [keyboard_publisher]: Kirim perintah: maju`<br>`[INFO] [1798428559.101009676] [turtle_controller]: Perintah diterima: maju` (sesi 1: 4 kali, sesi 2: 5 kali) | teramati di *log* |
| `S` atau panah bawah | Kura-kura terus mundur | `[INFO] [1798428563.941506292] [keyboard_publisher]: Kirim perintah: mundur`<br>`[INFO] [1798428563.941549004] [turtle_controller]: Perintah diterima: mundur` (sesi 1: 4 kali, sesi 2: 4 kali) | teramati di *log* |
| `A` atau panah kiri | Berbelok ke kiri sekitar 0,3 detik | `[INFO] [1798428561.522020092] [keyboard_publisher]: Kirim perintah: kiri`<br>`[INFO] [1798428561.522274149] [turtle_controller]: Perintah diterima: kiri` (sesi 1: 4 kali, sesi 2: 5 kali) | teramati di *log* |
| `D` atau panah kanan | Berbelok ke kanan sekitar 0,3 detik | `[INFO] [1798428565.621755074] [keyboard_publisher]: Kirim perintah: kanan`<br>`[INFO] [1798428565.621858386] [turtle_controller]: Perintah diterima: kanan` (sesi 1: 4 kali, sesi 2: 3 kali) | teramati di *log* |
| Spasi | Gerak lurus berhenti | `[INFO] [1798428765.088199155] [keyboard_publisher]: Kirim perintah: berhenti`<br>`[INFO] [1798428765.088415534] [turtle_controller]: Perintah diterima: berhenti` (sesi 1: 0 kali, sesi 2: 2 kali) | teramati di *log* |
| `1` | Mode lambat (lurus 0,8; putar 0,8) | `[INFO] [1798428567.341705147] [keyboard_publisher]: Kirim perintah: lambat`<br>`[INFO] [1798428567.342086666] [turtle_controller]: Perintah diterima: lambat` (sesi 1: 2 kali, sesi 2: 1 kali) | teramati di *log* |
| `2` | Mode normal (lurus 1,5; putar 1,5) | `[INFO] [1798428569.061690522] [keyboard_publisher]: Kirim perintah: normal`<br>`[INFO] [1798428569.062295878] [turtle_controller]: Perintah diterima: normal` (sesi 1: 2 kali, sesi 2: 1 kali) | teramati di *log* |
| `3` | Mode cepat (lurus 2,5; putar 2,0) | `[INFO] [1798428570.701740819] [keyboard_publisher]: Kirim perintah: cepat`<br>`[INFO] [1798428570.702097589] [turtle_controller]: Perintah diterima: cepat` (sesi 1: 2 kali, sesi 2: 1 kali) | teramati di *log* |
| `Q` | *Node* `keyboard_publisher` keluar | `[INFO] [1798428810.828280458] [keyboard_publisher]: Keluar dari kontrol keyboard` (sesi 1: 0 kali, sesi 2: 1 kali) | teramati di *log* |
| Bergerak (maju atau mundur) menuju dinding | Peringatan muncul dan gerak lurus berhenti | `[WARN] [1798428562.166647584] [turtle_controller]: Dekat dinding, kura-kura berhenti otomatis` (sesi 1: 6 kali, sesi 2: 6 kali) | teramati di *log* |

Catatan penguji: pada uji kedua, peringatan dinding pertama terjadi karena posisi awal kura-kura dekat dinding dari uji sebelumnya.

### Uji tombol panah (sesi 3)

Menurut penguji, gerak pada sesi ini dikendalikan dengan tombol panah. Ke-10 perintah yang dikirim tercatat diterima.

| Input | Yang diharapkan | Hasil teramati | Status |
|---|---|---|---|
| Panah atas | Sama seperti `W` | `[INFO] [1798429346.855297954] [keyboard_publisher]: Kirim perintah: maju`<br>`[INFO] [1798429346.841480730] [turtle_controller]: Perintah diterima: maju` (2 kali) | teramati di *log* |
| Panah bawah | Sama seperti `S` | `[INFO] [1798429352.020743418] [keyboard_publisher]: Kirim perintah: mundur`<br>`[INFO] [1798429352.021222544] [turtle_controller]: Perintah diterima: mundur` (2 kali) | teramati di *log* |
| Panah kiri | Sama seperti `A` | `[INFO] [1798429354.201116672] [keyboard_publisher]: Kirim perintah: kiri`<br>`[INFO] [1798429354.201379617] [turtle_controller]: Perintah diterima: kiri` (2 kali) | teramati di *log* |
| Panah kanan | Sama seperti `D` | `[INFO] [1798429349.881079733] [keyboard_publisher]: Kirim perintah: kanan`<br>`[INFO] [1798429349.881230474] [turtle_controller]: Perintah diterima: kanan` (3 kali) | teramati di *log* |
| Spasi | Gerak lurus berhenti | `[INFO] [1798429365.740731804] [keyboard_publisher]: Kirim perintah: berhenti`<br>`[INFO] [1798429365.741076626] [turtle_controller]: Perintah diterima: berhenti` (1 kali) | teramati di *log* |

Pada sesi ini peringatan `Dekat dinding, kura-kura berhenti otomatis` muncul 2 kali, dan `Keluar dari kontrol keyboard` tercatat 1 kali.

## Lintasan kura-kura

![Lintasan kura-kura di jendela turtlesim]({{ "/assets/images/pengujian-lintasan.png" | relative_url }})

*Lintasan kura-kura di turtlesim saat pengujian.*

Gambar memperlihatkan lintasan lurus dan beberapa belokan melengkung. Ujung-ujung lintasan di dekat sisi jendela tidak sampai menyentuh tepi. Gambar ini tidak menunjukkan tombol mana yang menghasilkan tiap garis.

## Keterbatasan

- Kontrol hanya lewat *keyboard* di terminal, dan terminal 3 (tempat `keyboard_publisher` berjalan) harus aktif saat tombol ditekan.
- Keluaran hanya simulasi 2D di *turtlesim*, tanpa *hardware* tambahan.
- Satu-satunya "sensor" adalah batas dinding yang dihitung dari data `turtle1/pose`.
- Sistem hanya diuji di Ubuntu 24.04 pada WSL 2 dengan ROS 2 Jazzy.
- Tidak ada pengujian otomatis.
