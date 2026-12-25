---
title: 2. Pendahuluan
nav_order: 3
---

# Pendahuluan

## Latar belakang

ROS 2 (*Robot Operating System 2*) adalah kerangka kerja perangkat lunak untuk membangun sistem robotik dari bagian-bagian kecil yang disebut *node*. Tiap *node* mengerjakan satu tugas, misalnya membaca sensor atau menggerakkan motor, dan *node* saling bertukar data lewat topik dengan pola *publish* dan *subscribe*. Pemisahan seperti ini membuat sistem lebih mudah diuji, diganti sebagian, dan dikembangkan.

Pola masukan, pengolahan, lalu keluaran juga muncul pada sistem robotik medis, misalnya ketika perintah operator diterjemahkan menjadi gerakan alat. Tugas besar ini mengambil pola itu dalam bentuk paling sederhana: perintah dari *keyboard* diolah oleh sebuah *node*, lalu menggerakkan kura-kura virtual di *turtlesim*.

## Tujuan

1. Membuat satu *package* ROS 2 yang berisi minimal dua *node*, yaitu satu *publisher* dan satu *subscriber*.
2. Menghubungkan perangkat masukan (*keyboard*) dan perangkat keluaran (layar *turtlesim*) lewat *node* tersebut.
3. Mendokumentasikan seluruh langkahnya sehingga bisa diulang oleh orang lain.

## Gambaran sistem

| Bagian | Peran |
|---|---|
| *Keyboard* | Perangkat masukan |
| `keyboard_publisher` | *Node* *publisher*. Membaca tombol dan menerbitkan perintah ke topik `keyboard_command` |
| `turtle_controller` | *Node* *subscriber*. Menerima perintah, mengatur kecepatan, menjaga kura-kura dari dinding, lalu menerbitkan `Twist` ke `turtle1/cmd_vel` |
| `turtlesim` | Perangkat keluaran berupa layar yang menampilkan gerak kura-kura |

## Kesesuaian dengan spesifikasi tugas

| Ketentuan tugas | Pemenuhan |
|---|---|
| Sistem berbentuk *package* ROS 2 dengan minimal dua *node*, satu *publisher* dan satu *subscriber* | *Package* `smart_turtle` berisi `keyboard_publisher` (*publisher*) dan `turtle_controller` (*subscriber*) |
| *Node* *publisher* menerima data dari perangkat masukan | `keyboard_publisher` membaca tombol dari *keyboard* |
| *Node* *subscriber* mengirim sinyal perintah ke perangkat keluaran | `turtle_controller` mengirim perintah gerak ke *turtlesim* lewat `turtle1/cmd_vel` |
| Dokumentasi daring dengan enam bagian wajib | Situs ini, bagian 1 sampai 6 |

## Ruang lingkup dan batasan

Sistem berjalan sepenuhnya di komputer, tanpa mikrokontroler atau sensor tambahan. *Keyboard* dipilih sebagai perangkat masukan dan *turtlesim* sebagai perangkat keluaran, dua-duanya termasuk pilihan yang dibolehkan dalam spesifikasi tugas. ROS 2 dijalankan di Ubuntu 24.04 di dalam WSL 2 pada Windows 11.
