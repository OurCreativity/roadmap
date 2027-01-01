# Latihan 3: Gratis ongkir

**Konsep baru:** program yang bisa memilih.

## Materi

`if` menjalankan kode cuma kalau syaratnya benar. `else` dijalankan kalau nggak.

```python
nilai = int(input("Nilai: "))

if nilai >= 75:
    print("Lulus")
else:
    print("Remedial")
```

Dua hal yang gampang kelewat:

- Ada titik dua `:` di akhir baris `if` dan `else`.
- Baris di bawahnya menjorok empat spasi. Itu cara Python tahu baris mana yang ikut syarat.

| Tanda | Artinya |
|:--|:--|
| `>` | lebih dari |
| `>=` | lebih dari atau sama dengan |
| `<` | kurang dari |
| `==` | sama dengan |

Ingat: `=` buat menyimpan nilai, `==` buat membandingkan.

**Coba tebak:** di contoh tadi, nilai 75 lulus atau remedial? Kalau tandanya diganti `>`, gimana?

## Tugas

Sebuah toko kasih gratis ongkir buat belanja **50000 atau lebih**. Di `ongkir.py`, tanyakan total belanja, lalu:

- kalau dapat, tampilkan tulisan yang ada kata `gratis`;
- kalau belum, tampilkan kurangnya berapa, tanpa kata `gratis`.

```text
Total belanja: 30000
Kurang 20000 lagi
```

```text
Total belanja: 50000
Kamu dapat gratis ongkir
```

## Kalau mentok

- `IndentationError`: jorokan barisnya nggak rapi. Pakai empat spasi.
- Belanja pas 50000 nggak dapat gratis: cek lagi bedanya `>` dan `>=`.

Lanjut ke [latihan 4](4-nabung.md).
