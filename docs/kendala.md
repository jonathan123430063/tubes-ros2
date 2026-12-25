---
title: 6. Kendala dan Solusi
nav_order: 7
---

# Kendala dan Solusi

Semua masalah di bawah ini benar-benar kami temui selama pengerjaan, bukan contoh rekaan. Urutannya mengikuti waktu kejadian.

| No | Kendala | Penyebab singkat |
|---|---|---|
| 1 | Perintah ROS gagal dengan pesan khas PowerShell | Perintah dijalankan di PowerShell, bukan di Ubuntu |
| 2 | Baris hasil ikut dijalankan sebagai perintah | Keluaran contoh ikut tersalin bersama perintah |
| 3 | `Package '...' not found` | Terminal belum memuat hasil *build* |
| 4 | *Node* tidak mati setelah Ctrl + Z | Ctrl + Z menangguhkan proses, bukan menghentikannya |
| 5 | Salah mengganti nama pengguna Linux | Teks contoh `NAMABARU` ikut diketik apa adanya |
| 6 | Lupa kata sandi Linux | Kata sandi lupa atau salah ketik |
| 7 | `tree: command not found` | Paket `tree` belum terpasang |
| 8 | Gambar RQT graph terlalu kecil | Grafik tidak otomatis memenuhi jendela |

## 1. Perintah ROS gagal dengan pesan khas PowerShell

**Gejala.** Perintah seperti `ros2 pkg create ...` menghasilkan `The term 'ros2' is not recognized as the name of a cmdlet`. Perintah `cat > berkas << 'EOF'` menghasilkan `The '<' operator is reserved for future use`. Di arah sebaliknya, mengetik `wsl -d Ubuntu-24.04` di dalam Ubuntu menghasilkan `Command 'wsl' not found`, dan mengetik `sudo` di PowerShell menghasilkan pesan bahwa *sudo* dinonaktifkan.

**Penyebab.** Windows Terminal membuka PowerShell dan Ubuntu dalam jendela yang mirip, sehingga perintah tertempel di *shell* yang salah.

**Solusi.** Lihat bentuk *prompt* sebelum menempelkan perintah. *Prompt* `PS C:\Users\...>` berarti PowerShell, sedangkan `nama@KOMPUTER:~$` berarti Ubuntu. Untuk membuka Ubuntu, klik panah kecil di sebelah tombol `+` dan pilih **Ubuntu-24.04**. Perintah `wsl` hanya dikenal di PowerShell, dan perintah `ros2`, `colcon`, serta `sudo` hanya berlaku di Ubuntu.

## 2. Baris hasil ikut dijalankan sebagai perintah

**Gejala.** Terminal menjawab `command not found` untuk baris yang diawali `[INFO]` atau untuk kata `bash`.

**Penyebab.** Saat menyalin dari panduan, baris keluaran contoh dan label bahasa pada kotak kode ikut tersalin.

**Solusi.** Salin hanya isi kotak kode berupa perintah. Baris `[INFO] ...` adalah hasil yang akan muncul, bukan sesuatu yang diketik.

## 3. Package not found

**Gejala.** `ros2 run belajar_ros penerima` menghasilkan `Package 'belajar_ros' not found`, padahal *build* sudah berhasil. Hal yang sama bisa terjadi pada `smart_turtle`.

**Penyebab.** Terminal itu dibuka sebelum `source install/setup.bash` ditambahkan ke `~/.bashrc`, sehingga ia belum mengenal *package* yang baru dibangun.

**Solusi.** Muat lingkungannya di terminal tersebut:

```bash
source ~/ros2_ws/install/setup.bash
```

Agar tidak berulang, tambahkan baris itu ke `~/.bashrc` (lihat [halaman 3.2]({{ "/langkah/siapkan-package/" | relative_url }})). Terminal yang dibuka sesudahnya langsung mengenal *package*.

## 4. Node tidak mati setelah Ctrl + Z

**Gejala.** Setelah menekan Ctrl + Z di terminal *node*, muncul tulisan `Stopped` dan *prompt* kembali, tetapi proses masih tersangkut di latar.

**Penyebab.** Ctrl + Z menangguhkan proses. Yang menghentikan program adalah Ctrl + C.

**Solusi.** Bunuh proses yang ditangguhkan dengan `kill %1` (angka 1 adalah nomor pekerjaan di tanda `[1]+`). Alternatifnya, jalankan `fg` untuk membawanya kembali lalu tekan Ctrl + C. Untuk seterusnya, hentikan *node* dengan Ctrl + C.

## 5. Salah mengganti nama pengguna Linux

**Gejala.** Setelah mengganti nama pengguna, *prompt*. menampilkan nama yang salah (`NAMABARU`), dan nama grup masih nama lama.

**Penyebab.** Perintah contoh memuat kata `NAMABARU` sebagai tempat pengisian nama, tetapi kata itu diketik apa adanya.

**Solusi.** Ganti nama dengan perintah yang diisi nama sungguhan. Dari PowerShell, jalankan sebagai *root* (isi `NAMA_LAMA` dan `NAMA_BARU` dengan nama yang dimaksud):

```powershell
wsl -d Ubuntu-24.04 -u root usermod -l NAMA_BARU -d /home/NAMA_BARU -m NAMA_LAMA
wsl -d Ubuntu-24.04 -u root groupmod -n NAMA_BARU NAMA_LAMA
```

Lalu pastikan berkas `/etc/wsl.conf` memuat nama pengguna yang baru pada bagian `[user]`, dan tutup WSL agar pengaturannya berlaku:

```ini
[user]
default=NAMA_BARU
```

```powershell
wsl --shutdown
```

## 6. Lupa kata sandi Linux

**Gejala.** `sudo` menjawab `Sorry, try again.` dan akhirnya `sudo: 2 incorrect password attempts`.

**Penyebab.** Kata sandi yang diketik tidak cocok. Ubuntu tidak menampilkan apa pun saat kata sandi diketik, sehingga salah ketik sulit disadari.

**Solusi.** Dari PowerShell, masuk sebagai *root*, yang tidak memerlukan kata sandi di WSL, lalu atur kata sandi baru (isi `NAMA_PENGGUNA`):

```powershell
wsl -d Ubuntu-24.04 -u root passwd NAMA_PENGGUNA
```

Kata sandi baru diketik sendiri di terminal itu. Untuk perintah yang hanya perlu dijalankan sekali, `-u root` juga bisa dipasang langsung di depannya, seperti pada kendala berikut.

## 7. tree: command not found

**Gejala.** Perintah `tree` menjawab `Command 'tree' not found`.

**Penyebab.** Paket `tree` tidak termasuk instalasi bawaan.

**Solusi.** Pasang paketnya. Di Ubuntu cukup `sudo apt install -y tree`. Karena kami saat itu lupa kata sandi *sudo*, pemasangan dilakukan dari PowerShell sebagai *root* tanpa kata sandi:

```powershell
wsl -d Ubuntu-24.04 -u root apt install -y tree
```

## 8. Gambar RQT graph terlalu kecil

**Gejala.** Jendela `rqt_graph` terbuka, tetapi grafiknya mengecil di tengah dan tulisannya tidak terbaca.

**Penyebab.** Grafik tidak otomatis diperbesar mengikuti ukuran jendela.

**Solusi.** Klik ikon persegi dengan panah ke empat sudut di sebelah kotak centang **Fit** (di baris pengaturan atas), atau putar roda *mouse* di atas grafik. Pastikan pilihan di kiri atas adalah **Nodes/Topics (all)** lalu tekan *refresh*.
