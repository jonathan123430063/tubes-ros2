---
title: 3.4 Menjalankan Node
parent: 3. Langkah Pembuatan
nav_order: 4
---

# Menjalankan Node

Sistem membutuhkan tiga terminal Ubuntu yang berjalan bersamaan. Kalau *package* sudah ditambahkan ke `~/.bashrc` seperti di [halaman 3.2]({{ "/langkah/siapkan-package/" | relative_url }}), terminal baru langsung mengenalnya. Kalau belum, jalankan `source ~/ros2_ws/install/setup.bash` di tiap terminal.

## Langkah menjalankan

**Terminal 1: turtlesim.** Jendela biru berisi kura-kura akan muncul.

```bash
ros2 run turtlesim turtlesim_node
```

**Terminal 2: pengendali.** *Node* ini tidak mencetak apa-apa sampai ada perintah masuk.

```bash
ros2 run smart_turtle turtle_controller
```

**Terminal 3: keyboard.** Daftar tombol muncul di terminal ini. Terminal ini harus dalam keadaan aktif (diklik) saat tombol ditekan.

```bash
ros2 run smart_turtle keyboard_publisher
```

## Tombol

| Tombol | Fungsi |
|---|---|
| `W` atau panah atas | Maju |
| `S` atau panah bawah | Mundur |
| `A` atau panah kiri | Belok kiri |
| `D` atau panah kanan | Belok kanan |
| Spasi | Berhenti |
| `1`, `2`, `3` | Kecepatan lambat, normal, cepat |
| `Q` | Keluar dari *node* keyboard |

## Hasil yang diharapkan

Tiap tombol yang ditekan menghasilkan satu baris log di terminal 3, misalnya (angka panjang di depan adalah waktu, jadi nilainya akan berbeda di komputer lain):

```
[INFO] [1798184061.785345786] [keyboard_publisher]: Kirim perintah: maju
```

Terminal 2 mencatat penerimaannya:

```
[INFO] [1798184061.785429214] [turtle_controller]: Perintah diterima: maju
```

Kura-kura di jendela *turtlesim* lalu bergerak. Tekan `3` sebelum `W` untuk berjalan lebih cepat. Biarkan kura-kura menuju dinding tanpa menekan apa-apa lagi: ia berhenti sendiri kira-kira satu satuan sebelum tepi, dan terminal 2 mencetak peringatan:

```
[WARN] [1798184064.968501738] [turtle_controller]: Dekat dinding, kura-kura berhenti otomatis
```

Putar kura-kura dengan `A` atau `D` sampai menjauhi dinding, lalu tekan `W` lagi, dan ia bisa berjalan kembali.

## Memeriksa sistem dari terminal lain

Buka terminal keempat untuk melihat apa yang sedang berjalan:

```bash
ros2 node list
ros2 topic list
ros2 topic echo /keyboard_command
```

Daftar *node* memuat `/keyboard_publisher`, `/turtle_controller`, dan `/turtlesim`. Daftar topik memuat antara lain `/keyboard_command`, `/turtle1/cmd_vel`, dan `/turtle1/pose`. Perintah `echo` menampilkan tiap perintah keyboard begitu ditekan (hentikan dengan Ctrl + C).

Tampilan grafisnya dibahas di [bagian 5, RQT graph]({{ "/rqt-graph/" | relative_url }}).

## Menghentikan

Tekan `Q` di terminal keyboard, lalu Ctrl + C di terminal pengendali dan terminal *turtlesim*.
