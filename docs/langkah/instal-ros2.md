---
title: 3.1 Instal ROS 2
parent: 3. Langkah Pembuatan
nav_order: 1
---
# Instal ROS 2 Jazzy di WSL

Perintah di bawah mengikuti panduan instalasi resmi ROS 2 Jazzy untuk Ubuntu 24.04. Setiap langkah menyebut di mana perintahnya dijalankan, karena PowerShell dan Ubuntu sama-sama dibuka dari Windows Terminal dan gampang tertukar (lihat [kendala]({{ "/kendala/" | relative_url }})).

## Langkah 1. Pasang WSL 2 dan Ubuntu 24.04

Jalankan di **PowerShell sebagai administrator** (klik kanan menu Start, pilih Terminal (Admin)):

```powershell
wsl --install -d Ubuntu-24.04
```

*Restart* komputer kalau diminta. Saat Ubuntu terbuka pertama kali, ia meminta nama pengguna dan kata sandi Linux. Kata sandi tidak tampil saat diketik, itu normal.

Pastikan distribusinya memakai WSL versi 2:

```powershell
wsl -l -v
```

Kolom `VERSION` untuk `Ubuntu-24.04` harus bernilai `2`.

## Langkah 2. Atur locale

Mulai dari sini semua perintah dijalankan di **terminal Ubuntu** (*prompt* berbentuk `nama@KOMPUTER:~$`). Ubuntu bisa dibuka dari panah di sebelah tombol `+` di Windows Terminal, atau lewat `wsl -d Ubuntu-24.04` dari PowerShell.

```bash
sudo apt update && sudo apt install -y locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
locale
```

Keluaran `locale` harus memuat `en_US.UTF-8`.

## Langkah 3. Tambahkan repositori ROS 2

```bash
sudo apt install -y software-properties-common curl
sudo add-apt-repository universe
export ROS_APT_SOURCE_VERSION=$(curl -fsSL -o /dev/null -w '%{url_effective}' https://github.com/ros-infrastructure/ros-apt-source/releases/latest | awk -F/ '{print $NF}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo ${UBUNTU_CODENAME:-${VERSION_CODENAME}})_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
```

Perintah `add-apt-repository universe` boleh menjawab bahwa repositori sudah aktif.

## Langkah 4. Pasang ROS 2 dan alat pengembangan

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install -y ros-jazzy-desktop ros-dev-tools
```

Pemasangan mengunduh paket dalam jumlah besar, jadi lamanya bergantung pada koneksi internet. Paket `ros-jazzy-desktop` sudah membawa `turtlesim` dan `rqt_graph`, sehingga keduanya tidak perlu dipasang terpisah.

## Langkah 5. Muat lingkungan ROS otomatis

Supaya setiap terminal baru langsung mengenal perintah `ros2`, tambahkan baris `source` ke `~/.bashrc`:

```bash
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
source ~/.bashrc
printenv ROS_DISTRO
```

Perintah terakhir harus menampilkan `jazzy`.

## Langkah 6. Uji dengan talker dan listener

Buka dua terminal Ubuntu. Di terminal pertama:

```bash
ros2 run demo_nodes_cpp talker
```

Di terminal kedua:

```bash
ros2 run demo_nodes_py listener
```

*Talker* mencetak `Publishing: 'Hello World: 1'` dan seterusnya, sedangkan *listener* mencetak `I heard: [Hello World: 1]`. Kalau keduanya muncul, ROS 2 sudah bekerja. Hentikan keduanya dengan Ctrl + C.

## Langkah 7. Uji tampilan grafis

Jalankan:

```bash
ros2 run turtlesim turtlesim_node
```

Jendela biru berisi seekor kura-kura harus muncul di Windows. Pada Windows 11, aplikasi grafis Linux di WSL tampil tanpa pengaturan tambahan. Tutup dengan Ctrl + C di terminalnya.
