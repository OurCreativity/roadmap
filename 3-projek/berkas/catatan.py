# Catatan jajan. Panduannya ada di 3-projek/README.md

import csv
from pathlib import Path


def baca(nama_file):
    """Baca file CSV jadi daftar kamus. Bagian ini sudah jadi."""
    catatan = []
    lokasi = Path(__file__).with_name(nama_file)
    with open(lokasi, encoding="utf-8-sig") as file:
        for baris in csv.DictReader(file):
            baris["harga"] = int(baris["harga"])
            catatan.append(baris)
    return catatan


def total(catatan):
    pass  # 1. jumlahkan semua harga


def per_kategori(catatan):
    pass  # 2. kamus berisi total tiap kategori


def paling_mahal(catatan):
    pass  # 3. catatan dengan harga tertinggi


# 4. Tampilkan laporannya di bawah ini.
catatan = baca("jajan.csv")
print(catatan)

# 5. Tambah satu fitur idemu sendiri.
