---
title: 5. RQT Graph
nav_order: 6
---

# RQT Graph

`rqt_graph` menggambar *node* dan topik yang sedang aktif beserta arah aliran datanya. Gambar di bawah diambil saat `turtlesim_node`, `turtle_controller`, dan `keyboard_publisher` berjalan bersamaan.

![RQT graph yang menampilkan node keyboard_publisher, turtle_controller, dan turtlesim beserta topiknya]({{ "/assets/images/rqt-graph.png" | relative_url }})

*RQT graph sistem Smart Turtle. Bentuk oval adalah node, persegi adalah topik.*

## Cara menampilkan

Dengan ketiga *node* masih berjalan, buka terminal baru dan jalankan:

```bash
rqt_graph
```

Pada daftar pilihan di kiri atas, pilih **Nodes/Topics (all)**, lalu klik tombol *refresh*. Jendelanya bisa butuh beberapa detik untuk muncul.

## Cara membaca

| Elemen | Nama | Keterangan |
|---|---|---|
| Oval | `/keyboard_publisher` | *Node* buatan kami, *publisher* |
| Oval | `/turtle_controller` | *Node* buatan kami, *subscriber* |
| Oval | `/turtlesim` | *Node* bawaan ROS 2 yang menggambar kura-kura |
| Persegi | `/keyboard_command` | Perintah keyboard, dari `keyboard_publisher` ke `turtle_controller` |
| Persegi | `/turtle1/cmd_vel` | Perintah kecepatan, dari `turtle_controller` ke `turtlesim` |
| Persegi | `/turtle1/pose` | Posisi dan arah kura-kura, dari `turtlesim` kembali ke `turtle_controller` |

Alurnya: `keyboard_publisher` menerbitkan ke `/keyboard_command`, `turtle_controller` membacanya lalu menerbitkan ke `/turtle1/cmd_vel`, dan `turtlesim` menggerakkan kura-kura. Topik `/turtle1/pose` membentuk jalur umpan balik yang dipakai `turtle_controller` untuk mengetahui jarak kura-kura ke dinding.

Kotak besar berlabel `/turtle1` hanyalah pengelompokan *namespace* dari RQT, jadi nama topik di dalamnya tetap lengkap.
