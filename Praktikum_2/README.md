# The Knight's Tour

Tugas Praktikum 2 Teori Graf (Kelompok 19).
Program mencari rute **Knight's Tour** pada papan catur 8×8, yaitu perjalanan bidak kuda yang mengunjungi seluruh 64 kotak tepat satu kali dengan gerakan huruf L, menggunakan **aturan Warnsdorff** dan tampilan GUI **Tkinter**.

## Cara Kerja Singkat

- Setiap kotak papan = vertex, dan langkah sah kuda (gerakan huruf L) = edge.
- Kuda hanya dapat melangkah ke kotak tetangga yang belum pernah dikunjungi.
- **Aturan Warnsdorff**: selalu pilih kotak tujuan dengan jumlah langkah lanjutan paling sedikit.
- **Open tour** = seluruh 64 kotak dikunjungi; **Closed tour** = seluruh 64 kotak dikunjungi dan kotak terakhir dapat menyerang kembali kotak awal.

Jika ada beberapa pilihan dengan jumlah langkah lanjutan yang sama, program memilih secara acak. Jika percobaan menemui jalan buntu atau belum memenuhi syarat mode yang dipilih, pencarian diulang otomatis hingga rute ditemukan.

## Cara Menjalankan

Pastikan Python 3 (beserta modul bawaan `tkinter`) sudah terpasang, lalu buka terminal di folder proyek dan jalankan:

```
python Praktikum2_TeoGraf_Klmpk_19.py
```

Jika tidak berhasil, coba `python3` atau `py`.

## Alur Penggunaan

Setelah program berjalan, jendela **The Knight's Tour** muncul dengan papan catur 8×8, pilihan mode di kiri bawah, dan tombol **Mulai** di kanan bawah:

| Kontrol | Fungsi | Keterangan |
|---|---|---|
| Klik kotak papan | Menentukan kotak awal kuda | Default di pojok kiri atas, baris 0 kolom 0 |
| `Open tour` | Mode tur terbuka (default) | Kuda mengunjungi 64 kotak tanpa harus kembali ke kotak awal |
| `Closed tour` | Mode tur tertutup | Kotak ke-64 harus terhubung ke kotak awal dalam satu langkah kuda |
| `Mulai` | Mencari dan menganimasikan rute | Jika animasi sebelumnya masih berjalan, animasi lama dihentikan dulu |

Mengklik kotak pada papan saat animasi sedang berjalan akan menghentikan animasi dan memindahkan bidak kuda (`♞`) ke kotak awal yang baru.

Karena penentuan langkah seri bersifat acak, menekan **Mulai** kembali dapat menghasilkan rute yang berbeda dari kotak awal yang sama.

## Output

Saat tombol **Mulai** ditekan, program menampilkan animasi rute pada papan catur:

1. Papan catur 8×8 (warna terang dan gelap) dengan bidak kuda (`♞`) di kotak awal.
2. Animasi langkah demi langkah dengan jeda 80 milidetik hingga seluruh 64 kotak dikunjungi.
3. Garis merah yang menghubungkan urutan langkah kuda dari awal hingga akhir.
4. Nomor urutan langkah (`1` sampai `64`) di tengah setiap kotak yang dikunjungi.
5. Garis biru putus-putus dari kotak terakhir (`64`) kembali ke kotak awal (`1`), khusus saat mode **Closed tour** selesai.

### Contoh (posisi awal pojok kiri atas, mode `Closed tour`)

Salah satu kemungkinan urutan langkah yang tampil di papan:

```
 1 54 15 32 63 28 13 30
16 33 64 53 14 31 62 27
55  2 47 50 61 58 29 12
34 17 52 57 46 49 26 59
 3 56 35 48 51 60 11 42
18 37 20 45 40 43  8 25
21  4 39 36 23  6 41 10
38 19 22  5 44  9 24  7
```

Pada jendela program, angka `1` hingga `64` di atas dihubungkan garis merah, sedangkan kotak `64` (baris 1, kolom 2) terhubung kembali ke kotak `1` (baris 0, kolom 0) dengan garis biru putus-putus.