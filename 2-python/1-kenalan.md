# Latihan 1: Kenalan

**Konsep baru:** menampilkan tulisan dan menyimpan nilai.

## Materi

`print` menampilkan sesuatu ke layar. Tulisan harus diapit tanda kutip.

```python
print("Selamat pagi")
```

**Variabel** itu nama buat menyimpan nilai, supaya bisa dipakai lagi.

```python
hewan = "kucing"
jumlah = 3
print(f"Aku punya {jumlah} {hewan}")
```

Hasilnya:

```text
Aku punya 3 kucing
```

Huruf `f` sebelum tanda kutip bikin nama di dalam `{ }` diganti dengan isinya.

**Coba tebak:** kalau huruf `f`-nya dihapus, apa yang muncul? Tebak dulu, baru coba.

## Tugas

Di `kenalan.py`, tampilkan dua baris seperti ini, pakai nama panggilan dan hobimu sendiri:

```text
Halo, aku Sari
Aku suka main bola
```

Simpan nama dan hobi di variabel, jangan langsung ditulis di dalam `print`.

## Kalau mentok

- `SyntaxError`: biasanya ada tanda kutip atau kurung yang belum ditutup.
- Yang muncul malah `{nama}`: huruf `f` di depan tanda kutip ketinggalan.

Lanjut ke [latihan 2](2-jajan.md).
