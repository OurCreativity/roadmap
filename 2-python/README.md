# Tahap 2: Dasar Python

Python itu bahasa pemrograman yang tulisannya dekat dengan bahasa Inggris sehari-hari, jadi enak buat mulai. Di tahap ini kamu bikin lima program kecil.

| Latihan | Konsep baru | File yang dikerjakan |
|:--|:--|:--|
| [1. Kenalan](1-kenalan.md) | `print` dan variabel | `kenalan.py` |
| [2. Total jajan](2-jajan.md) | `input` dan angka | `jajan.py` |
| [3. Gratis ongkir](3-ongkir.md) | `if` dan `else` | `ongkir.py` |
| [4. Nabung](4-nabung.md) | `while` | `nabung.py` |
| [5. Rata-rata](5-rata.md) | Fungsi, daftar, dan `for` | `rata.py` |

## Siapkan tempat ngoding

Buka fork kamu (`github.com/USERNAME_KAMU/roadmap`), lalu klik **Sync fork** supaya isinya sama dengan yang terbaru. Setelah itu pilih salah satu.

**Di browser.** Klik **Code**, tab **Codespaces**, lalu **Create codespace on main**. Editor dan Python-nya sudah siap di sana, jadi laptop kentang pun bisa. Akun gratis dapat jatah pemakaian tiap bulan, jadi matikan codespace-nya kalau sudah selesai.

**Di laptop.** Pasang [Python](https://www.python.org/downloads/), [Git](https://git-scm.com/downloads), dan [VS Code](https://code.visualstudio.com/). Di Windows, centang **Add python.exe to PATH** waktu memasang Python. Lalu buka terminal:

```bash
git clone https://github.com/USERNAME_KAMU/roadmap.git
cd roadmap
```

Kenalkan dirimu ke Git sekali saja. Nama dan email ini ikut tercatat di tiap commit dan bisa dilihat siapa saja, jadi pakai email samaran dari [setelan email GitHub](https://github.com/settings/emails) yang akhirannya `@users.noreply.github.com`.

```bash
git config --global user.name "USERNAME_KAMU"
git config --global user.email "EMAIL_SAMARAN_KAMU"
```

Di Mac dan Linux, perintah `python` mungkin harus diketik `python3`.

## Mulai mengerjakan

Semua perintah diketik di terminal, dari folder utama `roadmap`. Ganti `USERNAME_KAMU` dengan username-mu.

1. Bikin branch baru buat tahap ini.

   ```bash
   git switch -c tahap-2
   ```

2. Salin file latihan ke foldermu.

   ```bash
   python cek.py mulai USERNAME_KAMU 2
   ```

3. Kerjakan latihan 1, lalu jalankan.

   ```bash
   python peserta/USERNAME_KAMU/tahap-2/kenalan.py
   ```

4. Cek semua latihanmu. Perintah ini sama dengan yang dipakai waktu tugasmu dicek di GitHub.

   ```bash
   python cek.py USERNAME_KAMU 2
   ```

## Kirim tugasnya

Nggak harus lima-limanya sekaligus. Kalau mau mencicil, hapus dulu file latihan yang belum kamu kerjakan. Nanti ambil lagi dengan perintah `mulai` yang tadi, file yang sudah ada nggak akan tertimpa.

```bash
git add peserta/USERNAME_KAMU
git commit -m "Tahap 2 USERNAME_KAMU"
git push -u origin tahap-2
```

Buka fork kamu di GitHub, lalu klik **Compare & pull request**.

## Cara membaca error

Error itu petunjuk, bukan tanda kamu gagal. Baca dari **baris paling bawah**: di situ jenis error dan penyebabnya. Nomor barisnya ada sedikit di atasnya.

```text
  File "jajan.py", line 3
    total = harga * jumlh
NameError: name 'jumlh' is not defined
```

Artinya: di baris 3 ada nama `jumlh` yang belum pernah dibuat. Ternyata salah ketik, harusnya `jumlah`.

Mulai dari [latihan 1](1-kenalan.md).
