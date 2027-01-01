"""Pengecek tugas roadmap OC Koding.

Menyalin file latihan : python cek.py mulai USERNAME_KAMU 2
Mengecek tugas        : python cek.py USERNAME_KAMU 2

Cuma memakai pustaka bawaan Python, jadi nggak perlu memasang apa pun.
"""

import ast
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SINI = Path(__file__).resolve().parent
BATAS_DETIK = 5
BERKAS_AWAL = {"2": SINI / "2-python" / "latihan", "3": SINI / "3-projek" / "berkas"}
ISIAN_KENALAN = ["[nama panggilan]", "[alasanmu]", "[idemu]"]
ISIAN_README = [
    "[nama panggilan]",
    "[Programnya buat apa, dengan kata-katamu sendiri]",
    "[Perintah yang harus diketik]",
    "[Apa yang kamu tambahkan, dan kenapa]",
]
PETUNJUK = {
    "SyntaxError": "Biasanya ada tanda kutip, kurung, atau titik dua yang ketinggalan.",
    "IndentationError": "Jorokan barisnya belum rapi. Pakai empat spasi.",
    "NameError": "Ada nama yang belum dibuat, atau salah ketik.",
    "ValueError": "Ada tulisan yang nggak bisa diubah jadi angka. Cek urutan pertanyaannya.",
    "TypeError": "Jenis nilainya nggak cocok, misalnya tulisan dihitung bareng angka.",
    "EOFError": "Programmu bertanya lebih banyak dari yang diminta di tugas.",
    "ZeroDivisionError": "Ada pembagian dengan 0.",
    "ModuleNotFoundError": "Pakai yang bawaan Python saja, pustaka tambahan nggak tersedia di sini.",
}


class Belum(Exception):
    """Tugas belum pas. Pesannya ditampilkan ke peserta."""


# ---------- alat bantu ----------


def jelaskan(teks_error, nama_file):
    """Ubah error Python yang panjang jadi penjelasan singkat."""
    baris = [b for b in teks_error.strip().splitlines() if b.strip()]
    akhir = baris[-1].strip() if baris else "berhenti tanpa pesan error"
    nomor = re.findall(rf'{re.escape(nama_file)}", line (\d+)', teks_error)
    di = f" di baris {nomor[-1]}" if nomor else ""
    saran = PETUNJUK.get(akhir.split(":")[0], "")
    return f"Programnya error{di}: {akhir}" + (f"\n{saran}" if saran else "")


def jalankan(perintah, masukan, folder):
    """Jalankan kode peserta di proses terpisah, dengan batas waktu."""
    aman = ("PATH", "SYSTEMROOT", "TEMP", "TMP", "HOME", "LANG")
    env = {k: v for k, v in os.environ.items() if k.upper() in aman}
    env.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryFile() as keluar, tempfile.TemporaryFile() as error:
        try:
            proses = subprocess.run(
                [sys.executable, *perintah], input=masukan.encode(), stdout=keluar,
                stderr=error, cwd=folder, env=env, timeout=BATAS_DETIK,
            )
        except subprocess.TimeoutExpired:
            raise Belum(
                f"Programnya belum berhenti setelah {BATAS_DETIK} detik. "
                "Cek apakah syarat perulangannya bisa jadi salah."
            ) from None
        hasil = []
        for file in (keluar, error):
            ukuran = file.seek(0, 2)
            file.seek(max(0, ukuran - 100_000))
            hasil.append(file.read().decode("utf-8", "replace"))
    return proses.returncode, hasil[0], hasil[1]


def program(file, *jawaban):
    """Jalankan program dan kembalikan yang ditampilkannya."""
    masukan = "".join(f"{j}\n" for j in jawaban)
    kode, tampil, error = jalankan([str(file)], masukan, file.parent)
    if kode:
        raise Belum(jelaskan(error, file.name))
    return tampil


PEMANGGIL = """
import json, sys
file, tujuan = sys.argv[1:]
panggilan = json.loads(sys.stdin.readline())
ruang = {"__name__": "__main__", "__file__": file}
galat = None
sys.argv = [file]
kode = compile(open(file, encoding="utf-8").read(), file, "exec")
try:
    exec(kode, ruang)
except (EOFError, SystemExit):
    pass
hasil = []
for nama, isi in panggilan:
    if not callable(ruang.get(nama)):
        hasil.append({"hilang": True})
        continue
    nilai = ruang[nama](isi)
    try:
        json.dumps(nilai)
    except (TypeError, ValueError):
        nilai = repr(nilai)
    hasil.append({"nilai": nilai})
with open(tujuan, "w", encoding="utf-8") as f:
    json.dump(hasil, f)
"""


def panggil(file, panggilan):
    """Panggil fungsi buatan peserta, kembalikan hasilnya satu per satu."""
    with tempfile.TemporaryDirectory() as sementara:
        tujuan = Path(sementara) / "hasil.json"
        masukan = json.dumps(panggilan) + "\n" + "10000\n" * 50
        kode, _, error = jalankan(["-c", PEMANGGIL, str(file), str(tujuan)], masukan, file.parent)
        if kode or not tujuan.exists():
            raise Belum(jelaskan(error, file.name))
        hasil = json.loads(tujuan.read_text(encoding="utf-8"))
    for (nama, _), h in zip(panggilan, hasil):
        if "hilang" in h:
            raise Belum(f"Fungsi `{nama}` nggak ketemu. Namanya jangan diganti.")
    return [h["nilai"] for h in hasil]


def angka(teks):
    """Semua angka di teks. 15000, 15.000, dan Rp15,000 dianggap sama."""
    teks = re.sub(r"(?<=\d)[.,](?=\d{3}(?!\d))", "", teks)
    return [float(a) for a in re.findall(r"\d+(?:\.\d+)?", teks)]


def sama(hasil, harusnya):
    if isinstance(harusnya, (int, float)):
        cocok = isinstance(hasil, (int, float)) and not isinstance(hasil, bool)
        return cocok and abs(hasil - harusnya) < 0.01
    return hasil == harusnya


def banding(nama, isi, hasil, harusnya):
    if sama(hasil, harusnya):
        return
    saran = "\nKemungkinan `return`-nya ketinggalan, atau kamu memakai `print`." if hasil is None else ""
    raise Belum(f"`{nama}({isi})` harusnya {harusnya}, tapi hasilnya {hasil}.{saran}")


def cek_isian(teks, isian):
    sisa = [i for i in isian if i in teks]
    if sisa:
        raise Belum("Bagian ini belum diganti: " + ", ".join(sisa))


def cek_data_pribadi(teks):
    if re.search(r"(?<!\d)(?:\+?62|0)[\s-]?8\d{1,2}[\s-]?\d{3,4}[\s-]?\d{3,5}(?!\d)", teks):
        raise Belum("Sepertinya ada nomor HP. Hapus dulu, karena repo ini bisa dibaca siapa saja.")
    if re.search(r"[\w.+-]+@[\w-]+\.\w+", teks):
        raise Belum("Sepertinya ada alamat email. Hapus dulu, karena repo ini bisa dibaca siapa saja.")


# ---------- tahap 1 ----------


def cek_perkenalan(file):
    teks = file.read_text(encoding="utf-8", errors="replace")
    cek_isian(teks, ISIAN_KENALAN)
    cek_data_pribadi(teks)
    if not re.search(r"^# \S", teks, re.M):
        raise Belum("Judulnya belum ada. Awali dengan tanda # dan satu spasi.")
    for awal in ("Aku ikut karena:", "Yang mau kubuat suatu hari nanti:"):
        if not re.search(re.escape(awal) + r"[ \t]*\S", teks):
            raise Belum(f'Bagian "{awal}" belum ada isinya.')


# ---------- tahap 2 ----------


def cek_kenalan(file):
    tampil = program(file)
    baris = [b for b in tampil.splitlines() if b.strip()]
    if len(baris) < 2:
        raise Belum(f"Harusnya menampilkan dua baris, yang muncul baru {len(baris)}.")
    if "..." in tampil:
        raise Belum('Isi variabel `nama` masih "...". Ganti dengan nama panggilanmu.')
    if re.search(r"\{\w+\}", tampil):
        raise Belum("Yang muncul masih nama variabelnya. Tambahkan huruf f sebelum tanda kutip.")
    pohon = ast.parse(file.read_text(encoding="utf-8"))
    nama = [n for n in ast.walk(pohon) if isinstance(n, ast.Name)]
    dibuat = {n.id for n in nama if isinstance(n.ctx, ast.Store)}
    dipakai = {n.id for n in nama if isinstance(n.ctx, ast.Load)}
    if len(dibuat & dipakai) < 2:
        raise Belum("Simpan nama dan hobi di dua variabel, lalu pakai keduanya di dalam print.")


def cek_jajan(file):
    for harga, jumlah in [(5000, 3), (12500, 4), (700, 11)]:
        tampil = program(file, harga, jumlah)
        if harga * jumlah in angka(tampil):
            continue
        saran = ""
        if str(harga) * jumlah in tampil:
            saran = "\nHarganya masih dianggap tulisan. Ubah dulu dengan `int`."
        raise Belum(
            f"Harga {harga} dan jumlah {jumlah} harusnya {harga * jumlah}.\n"
            f"Yang muncul: {tampil.strip()[-200:]}{saran}"
        )


def cek_ongkir(file):
    for belanja in (30000, 50000, 49999, 125000):
        tampil = program(file, belanja)
        gratis = "gratis" in tampil.lower()
        if belanja >= 50000 and not gratis:
            saran = " Cek lagi bedanya > dan >=." if belanja == 50000 else ""
            raise Belum(f"Belanja {belanja} harusnya dapat gratis ongkir.{saran}")
        if belanja < 50000 and gratis:
            raise Belum(
                f"Belanja {belanja} belum dapat, jadi kata gratis jangan muncul, "
                "termasuk di kalimat pertanyaannya."
            )
        if belanja < 50000 and 50000 - belanja not in angka(tampil):
            raise Belum(f"Belanja {belanja} harusnya menampilkan kurangnya {50000 - belanja}.")


def cek_nabung(file):
    for target, tabungan, minggu in [
        (100000, 30000, 4), (90000, 30000, 3), (50000, 60000, 1), (1000000, 7000, 143),
    ]:
        baris = [b for b in program(file, target, tabungan).splitlines() if b.strip()]
        if not baris or minggu not in angka(baris[-1]):
            akhir = baris[-1].strip()[-200:] if baris else "(kosong)"
            raise Belum(
                f"Target {target} dengan tabungan {tabungan} harusnya {minggu} minggu.\n"
                f"Baris terakhirnya: {akhir}"
            )


def cek_rata(file):
    kasus = [
        ("rata_rata", [70, 80, 90], 80),
        ("rata_rata", [3, 4], 3.5),
        ("rata_rata", [], 0),
        ("di_atas_rata", [70, 80, 90], [90]),
        ("di_atas_rata", [9, 1, 8, 2], [9, 8]),
        ("di_atas_rata", [5, 5], []),
    ]
    hasil = panggil(file, [(nama, isi) for nama, isi, _ in kasus])
    for (nama, isi, harusnya), h in zip(kasus, hasil):
        banding(nama, isi, h, harusnya)


# ---------- tahap 3 ----------


def cek_data(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        baris = list(csv.DictReader(f))
    if not baris or not {"tanggal", "barang", "kategori", "harga"} <= set(baris[0]):
        raise Belum("Baris pertamanya harus: tanggal,barang,kategori,harga")
    for nomor, b in enumerate(baris, 2):
        if not re.fullmatch(r"\d+", (b["harga"] or "").strip()):
            raise Belum(f"Harga di baris {nomor} harus angka tanpa titik, misalnya 18000.")
    return sum(int(b["harga"]) for b in baris)


def cek_catatan(file):
    contoh = [
        {"tanggal": "2026-01-01", "barang": "roti", "kategori": "makanan", "harga": 8000},
        {"tanggal": "2026-01-02", "barang": "buku", "kategori": "sekolah", "harga": 21000},
        {"tanggal": "2026-01-03", "barang": "nasi", "kategori": "makanan", "harga": 12000},
    ]
    kasus = [
        ("total", 41000),
        ("per_kategori", {"makanan": 20000, "sekolah": 21000}),
        ("paling_mahal", contoh[1]),
    ]
    hasil = panggil(file, [(nama, contoh) for nama, _ in kasus])
    for (nama, harusnya), h in zip(kasus, hasil):
        banding(nama, "contoh", h, harusnya)
    data = file.with_name("jajan.csv")
    if not data.exists():
        raise Belum("File jajan.csv nggak ada di folder yang sama.")
    jumlah = cek_data(data)
    if jumlah not in angka(program(file, *[10000] * 50)):
        raise Belum(f"Laporannya belum menampilkan total jajan dari jajan.csv, yaitu {jumlah}.")


def cek_cerita(file):
    teks = file.read_text(encoding="utf-8", errors="replace")
    cek_isian(teks, ISIAN_README)
    cek_data_pribadi(teks)
    if len(teks.split()) < 20:
        raise Belum("Ceritanya masih terlalu pendek. Jelaskan programnya dan fitur tambahanmu.")


TUGAS = {
    "1": ("", {"perkenalan.md": cek_perkenalan}),
    "2": ("tahap-2", {
        "kenalan.py": cek_kenalan, "jajan.py": cek_jajan, "ongkir.py": cek_ongkir,
        "nabung.py": cek_nabung, "rata.py": cek_rata,
    }),
    "3": ("tahap-3", {"jajan.csv": cek_data, "catatan.py": cek_catatan, "README.md": cek_cerita}),
}


def polos(file):
    return file.read_text(encoding="utf-8", errors="replace").split()


def cek_tahap(folder, tahap):
    """Kembalikan daftar (file, status, pesan). Status: lulus, belum, kosong."""
    sub, daftar = TUGAS[tahap]
    hasil = []
    for nama, pengecek in daftar.items():
        file = folder / sub / nama
        awal = BERKAS_AWAL.get(tahap, SINI) / nama
        if not file.is_file():
            # Latihan Tahap 2 boleh dicicil. Tahap 1 dan 3 harus lengkap.
            status = "kosong" if tahap == "2" else "belum"
            hasil.append((nama, status, "Filenya belum ada."))
            continue
        if nama != "jajan.csv" and awal.is_file() and polos(awal) == polos(file):
            hasil.append((nama, "belum", "Belum dikerjakan, isinya masih sama seperti awal."))
            continue
        try:
            pengecek(file)
            hasil.append((nama, "lulus", ""))
        except Belum as b:
            hasil.append((nama, "belum", str(b)))
        except (OSError, UnicodeError, csv.Error, SyntaxError, ValueError) as e:
            hasil.append((nama, "belum", f"Filenya nggak bisa dibaca: {e}"))
    return hasil


# ---------- perintah ----------


def tampilkan(tahap, hasil):
    tanda = {"lulus": "[LULUS]", "belum": "[BELUM]", "kosong": "[ - ]  "}
    print(f"\nTahap {tahap}")
    for nama, status, pesan in hasil:
        print(f"  {tanda[status]} {nama}")
        for baris in pesan.splitlines():
            print(f"            {baris}")


def berhasil(hasil):
    status = [s for _, s, _ in hasil]
    return "lulus" in status and "belum" not in status


def folder_peserta(nama):
    if nama == "USERNAME_KAMU":
        sys.exit("Ganti USERNAME_KAMU dengan username GitHub kamu.")
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", nama):
        sys.exit(f"{nama} bukan username GitHub. Isinya cuma huruf, angka, dan tanda -.")
    return Path("peserta") / nama


def mulai(nama, tahap):
    if tahap not in BERKAS_AWAL:
        sys.exit("File latihan cuma ada untuk tahap 2 dan 3.")
    tujuan = folder_peserta(nama) / TUGAS[tahap][0]
    tujuan.mkdir(parents=True, exist_ok=True)
    for file in sorted(BERKAS_AWAL[tahap].iterdir()):
        if (tujuan / file.name).exists():
            print(f"Dilewati, sudah ada: {(tujuan / file.name).as_posix()}")
        else:
            shutil.copy(file, tujuan)
            print(f"Dibuat: {(tujuan / file.name).as_posix()}")


def cek_kiriman(akar, penulis, berubah):
    """Dipakai GitHub Actions. Mengecek isi satu pull request."""
    akar = Path(akar).resolve()
    tugas = [b for b in berubah if b.startswith("peserta/")]
    if not tugas:
        print("Pull request ini nggak berisi tugas, jadi nggak ada yang dicek.")
        return True
    punya = f"peserta/{penulis}/".lower()
    lain = [b for b in berubah if not b.lower().startswith(punya)]
    if lain:
        print(f"Tugas cuma boleh mengubah folder peserta/{penulis}. File ini ada di luar folder itu:")
        for b in lain[:20]:
            print(f"  - {b}")
        print("\nKembalikan file itu, atau kirim perubahannya di pull request terpisah.")
        return False
    folder = akar.joinpath(*tugas[0].split("/")[:2])
    for b in tugas:
        file = akar / b
        if file.is_symlink() or (file.is_file() and file.stat().st_size > 1_000_000):
            print(f"{b} nggak bisa diterima. Pakai file biasa yang ukurannya di bawah 1 MB.")
            return False
    isi = [b.split("/")[2:] for b in tugas]
    tahap = [t for t, (sub, d) in TUGAS.items() if any(i[0] == (sub or "perkenalan.md") for i in isi)]
    if not tahap:
        print("Nama filenya belum sesuai. Pakai perkenalan.md, atau folder tahap-2 dan tahap-3.")
        return False
    lulus = True
    for t in tahap:
        hasil = cek_tahap(folder, t)
        tampilkan(t, hasil)
        lulus = berhasil(hasil) and lulus
    print("\nSemua lulus. Tinggal tunggu maintainer." if lulus else
          "\nPerbaiki yang [BELUM], lalu commit lagi. Pull request-nya ikut berubah sendiri.")
    return lulus


def utama(arg):
    if len(arg) == 3 and arg[0] == "mulai":
        mulai(arg[1], arg[2])
    elif len(arg) == 3 and arg[0] == "kiriman":
        berubah = [b for b in sys.stdin.read().split("\0") if b]
        return 0 if cek_kiriman(arg[1], arg[2], berubah) else 1
    elif len(arg) == 2 and arg[1] in TUGAS:
        folder = folder_peserta(arg[0])
        if not folder.is_dir():
            sys.exit(f"Folder {folder.as_posix()} belum ada. Jalankan dari folder utama roadmap.")
        hasil = cek_tahap(folder.resolve(), arg[1])
        tampilkan(arg[1], hasil)
        return 0 if berhasil(hasil) else 1
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(utama(sys.argv[1:]))
