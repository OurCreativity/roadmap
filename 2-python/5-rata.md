# Latihan 5: Rata-rata

**Konsep baru:** daftar, `for`, dan fungsi.

## Materi

**Daftar** (list) menyimpan banyak nilai sekaligus. `for` mengambil isinya satu per satu.

```python
belanja = [5000, 12000, 3000]
total = 0

for harga in belanja:
    total = total + harga

print(total)         # 20000
print(len(belanja))  # 3, jumlah isinya
```

Buat menambah isi daftar, pakai `append`.

```python
mahal = []
mahal.append(12000)
```

**Fungsi** itu potongan kode yang diberi nama, supaya bisa dipakai berkali-kali. `return` mengembalikan hasilnya.

```python
def luas(panjang, lebar):
    return panjang * lebar

print(luas(3, 4))  # 12
print(luas(5, 5))  # 25
```

Bedanya `return` dan `print`: `print` cuma menampilkan ke layar. `return` menyerahkan hasilnya supaya bisa dihitung lagi oleh bagian lain.

**Coba tebak:** kalau `return` di atas diganti `print`, kenapa `luas(3, 4) + 1` jadi error?

## Tugas

Di `rata.py`, lengkapi dua fungsi:

- `rata_rata(angka)` mengembalikan rata-rata dari sebuah daftar. Kalau daftarnya kosong, kembalikan `0`.
- `di_atas_rata(angka)` mengembalikan daftar berisi angka yang **lebih besar** dari rata-ratanya, urutannya tetap.

```python
rata_rata([70, 80, 90])     # 80.0
di_atas_rata([70, 80, 90])  # [90]
```

Nama fungsinya jangan diganti, karena pengeceknya memanggil nama itu.

## Kalau mentok

- Hasilnya `None`: kamu lupa `return`, atau memakai `print`.
- `ZeroDivisionError`: daftar kosong isinya 0, dan angka nggak bisa dibagi 0. Tangani dulu dengan `if`.
- Cuma satu angka yang terhitung: `return`-nya kemungkinan ada di dalam `for`. Geser ke kiri.

Selesai semua? Kirim tugasnya, lalu lanjut ke [Tahap 3](../3-projek/README.md).
