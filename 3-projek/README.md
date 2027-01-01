# Tahap 3: Catatan jajan

Sekarang semua yang sudah kamu pelajari digabung jadi satu program yang bisa dipakai beneran: membaca catatan jajan, lalu menunjukkan uangnya habis ke mana.

Hasil akhirnya kira-kira begini:

```text
Total jajan: Rp81000
makanan: Rp45000
minuman: Rp21000
lainnya: Rp15000
Paling mahal: bakso (Rp18000)
```

## Dua hal baru

**Kamus** (dict) menyimpan pasangan nama dan nilai. Cocok buat satu catatan yang punya beberapa keterangan.

```python
catatan = {"barang": "bakso", "harga": 18000}
print(catatan["barang"])  # bakso
```

Kamus juga enak dipakai buat menjumlahkan per kelompok.

```python
jumlah = {}
for buah in ["apel", "jeruk", "apel"]:
    if buah not in jumlah:
        jumlah[buah] = 0
    jumlah[buah] = jumlah[buah] + 1

print(jumlah)  # {'apel': 2, 'jeruk': 1}
```

**CSV** itu tabel dalam bentuk teks biasa, tiap kolomnya dipisah koma. Excel dan Google Sheets bisa membuka dan menyimpannya.

```text
tanggal,barang,kategori,harga
2026-12-01,bakso,makanan,18000
```

Fungsi `baca` buat membaca CSV sudah disiapkan. Hasilnya daftar berisi kamus, satu kamus untuk tiap baris.

## Siapkan filenya

Klik **Sync fork** dulu di GitHub, lalu di terminal:

```bash
git switch main
git pull
git switch -c tahap-3
python cek.py mulai USERNAME_KAMU 3
```

Di `peserta/USERNAME_KAMU/tahap-3` sekarang ada tiga file:

| File | Isinya |
|:--|:--|
| `catatan.py` | Program yang kamu lengkapi |
| `jajan.csv` | Contoh data, boleh diganti dengan catatanmu sendiri |
| `README.md` | Cerita singkat tentang programmu |

## Tugas

Kerjakan satu per satu, dan jalankan programnya tiap selesai satu bagian.

```bash
python peserta/USERNAME_KAMU/tahap-3/catatan.py
```

1. `total(catatan)` mengembalikan jumlah semua harga.
2. `per_kategori(catatan)` mengembalikan kamus berisi total tiap kategori.
3. `paling_mahal(catatan)` mengembalikan catatan yang harganya paling tinggi, dalam bentuk kamus utuh.
4. Lengkapi bagian bawah supaya program menampilkan laporannya.
5. **Tambah satu fitur idemu sendiri.** Misalnya peringatan kalau lewat anggaran, jajan per tanggal, atau grafik batang dari huruf `#`.
6. Isi `README.md`: programnya buat apa, cara menjalankannya, dan fitur yang kamu tambahkan.

Cek hasilnya:

```bash
python cek.py USERNAME_KAMU 3
```

Nomor 5 nggak dicek otomatis. Itu bagian yang paling ditunggu maintainer waktu melihat PR-mu.

> [!IMPORTANT]
> Kalau memakai catatan jajan sungguhan, pastikan nggak ada nama orang lain atau nama tempat yang nggak mau kamu bagikan.

## Kirim

```bash
git add peserta/USERNAME_KAMU
git commit -m "Tahap 3 USERNAME_KAMU"
git push -u origin tahap-3
```

## Kamu sampai di sini

Waktu mulai, kamu belum tahu apa itu commit. Sekarang kamu punya program buatan sendiri yang bisa dilihat siapa saja.

- **Pamerkan** di [Pamer karya](https://github.com/orgs/OurCreativity/discussions/categories/pamer-karya).
- **Lanjut ke projek sungguhan.** [IhKorupsi](https://github.com/OurCreativity/IhKorupsi) juga membaca CSV transaksi, tapi buat mencari yang janggal. Pilih [tugas pemulanya](https://github.com/OurCreativity/IhKorupsi/issues?q=is%3Aopen+label%3A%22good+first+issue%22), lalu bilang kalau mau ambil.
- **Bantu yang baru mulai** di [Tanya](https://github.com/orgs/OurCreativity/discussions/categories/tanya). Menjelaskan ke orang lain bikin kamu makin paham.
