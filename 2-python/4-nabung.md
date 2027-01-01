# Latihan 4: Nabung

**Konsep baru:** mengulang sampai syarat terpenuhi.

## Materi

`while` mengulang kode di bawahnya **selama** syaratnya masih benar.

```python
air = 0
gelas = 0

while air < 1000:
    air = air + 300
    gelas = gelas + 1

print(f"Butuh {gelas} gelas")
```

Ikuti pelan-pelan, satu baris per putaran:

| Putaran | `air` | `gelas` | Masih di bawah 1000? |
|:--|:--|:--|:--|
| 1 | 300 | 1 | Ya, ulangi |
| 2 | 600 | 2 | Ya, ulangi |
| 3 | 900 | 3 | Ya, ulangi |
| 4 | 1200 | 4 | Nggak, berhenti |

Hasilnya `Butuh 4 gelas`.

**Coba tebak:** apa yang terjadi kalau baris `air = air + 300` dihapus? Kalau programmu nggak berhenti-berhenti, tekan `Ctrl + C`.

## Tugas

Kamu nabung tiap minggu buat beli sesuatu. Di `nabung.py`, tanyakan **target** dulu, lalu **tabungan per minggu**. Hitung butuh berapa minggu.

```text
Targetnya berapa: 100000
Nabung per minggu: 30000
Butuh 4 minggu
```

Jumlah minggunya harus ada di **baris terakhir**. Sebelum itu, kamu bebas menampilkan perkembangan tabungannya.

## Kalau mentok

- Hasilnya kurang atau lebih satu: bikin tabel putaran seperti di atas dengan angkamu sendiri.
- Programnya nggak pernah selesai: pastikan tabungannya bertambah **di dalam** `while`.

Lanjut ke [latihan 5](5-rata.md).
