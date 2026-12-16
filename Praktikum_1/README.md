# LIS dengan Tree

Tugas Praktikum 1 Teori Graf (Kelompok 19).
Program mencari **Largest Monotonically Increasing Subsequence (LIS)**, yaitu urutan angka naik terpanjang dari sebuah deret tanpa mengubah urutan posisinya, dengan pendekatan **tree**.

## Cara Kerja Singkat

- Root tree kosong.
- Anak root = semua angka dalam deret.
- Anak sebuah angka = angka setelahnya yang nilainya lebih besar.
- Jalur terpanjang dari root ke daun = LIS.

Karena tree bisa tumbuh hingga 2ⁿ node, deret dengan lebih dari 16 angka diselesaikan dengan Dynamic Programming (tree tidak dibuat).

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu buka terminal di folder proyek dan jalankan:

```
python Praktikum1_TeoGraf_Klmpk_19.py
```

Jika tidak berhasil, coba `python3` atau `py`.

## Alur Penggunaan

Setelah program berjalan, menu berikut muncul:

```
=== LIS dengan Tree ===
1. Input deret sendiri
2. Deret acak
3. Contoh slide (4,1,13,7,0,2,8,11,3)
0. Keluar
```

| Pilihan | Fungsi | Input yang diminta |
|---|---|---|
| `1` | Input deret sendiri | Bilangan bulat dipisah spasi atau koma, contoh: `5 2 8 6 3 6 9 7` |
| `2` | Deret acak (angka 0-20) | Jumlah elemen, contoh: `10` |
| `3` | Contoh dari slide | Tidak ada |
| `0` | Keluar | Tidak ada |

Untuk deret dengan 16 elemen atau kurang, program akan bertanya **"Tampilkan gambar tree? (y/n)"**. Ketik `y` untuk menampilkan struktur tree.

Input yang tidak valid (huruf, atau pilihan menu di luar 0-3) akan ditolak dengan pesan kesalahan, lalu menu ditampilkan kembali.

## Output

Untuk deret berukuran 16 elemen atau kurang, program menampilkan:

1. Gambar tree (jika dipilih).
2. Jumlah vertex (v) dan edge (e), yang membuktikan Teorema 2-2 (e = v − 1).
3. Tinggi tree.
4. Panjang LIS dan jumlah LIS yang mungkin.
5. Daftar semua LIS.
6. Hasil verifikasi dengan DP (cocok atau tidak cocok).

Untuk deret lebih dari 16 elemen, program menampilkan satu LIS dan panjangnya, dihitung dengan DP.

### Contoh (menu 3, deret `4, 1, 13, 7, 0, 2, 8, 11, 3`)

```
Vertex (v) = 49, edge (e) = 48  -> e = v - 1 (Teorema 2-2)
Tinggi tree = 4
Panjang LIS = 4
Jumlah LIS  = 4
  1. [4, 7, 8, 11]
  2. [1, 7, 8, 11]
  3. [1, 2, 8, 11]
  4. [0, 2, 8, 11]
Verifikasi DP: cocok
```