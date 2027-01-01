# Latihan 2: Total jajan

**Konsep baru:** menerima jawaban dari pengguna dan menghitungnya.

## Materi

`input` menampilkan pertanyaan, lalu menunggu jawaban.

```python
kota = input("Kamu dari kota mana? ")
print(f"Wah, {kota} ya!")
```

Yang sering bikin kaget: jawaban dari `input` **selalu dianggap tulisan**, walaupun isinya angka.

```python
umur = input("Umur: ")   # dijawab 15
print(umur * 2)          # hasilnya 1515, bukan 30
```

Ubah dulu jadi angka dengan `int`.

```python
umur = int(input("Umur: "))
print(umur * 2)          # 30
```

Hitungan dasarnya: `+` tambah, `-` kurang, `*` kali, `/` bagi.

**Coba tebak:** kenapa `"15" * 2` jadi `1515`?

## Tugas

Di `jajan.py`, tanyakan **harga** dulu, lalu **jumlah**, kemudian tampilkan totalnya.

```text
Harga satuan: 5000
Mau beli berapa: 3
Totalnya 15000
```

Urutan pertanyaannya jangan dibalik. Kalimatnya bebas.

## Kalau mentok

- Totalnya aneh, misalnya `500050005000`: harganya masih tulisan, belum diubah dengan `int`.
- `ValueError: invalid literal for int()`: yang kamu ketik bukan angka bulat. Ketik `5000`, bukan `5.000`.

Lanjut ke [latihan 3](3-ongkir.md).
