# Tahap 1: Kenalan dengan GitHub

Di akhir tahap ini, namamu ada di repo ini lewat pull request pertamamu. Semuanya dikerjakan di browser, belum perlu memasang apa pun.

## Istilah yang bakal sering muncul

| Istilah | Artinya |
|:--|:--|
| **Repo** | Folder projek yang disimpan di GitHub, lengkap dengan riwayat perubahannya |
| **Commit** | Satu simpanan perubahan, dengan catatan singkat tentang isinya |
| **Fork** | Salinan repo orang lain di akunmu, supaya kamu bebas mengubahnya |
| **Branch** | Jalur kerja terpisah, jadi perubahanmu nggak langsung mengganggu yang utama |
| **Pull request** (PR) | Permintaan supaya perubahanmu digabung ke repo aslinya |

Bayangkan kamu mau menambah resep di buku resep bersama. Kamu fotokopi bukunya (fork), tulis resepmu (commit), lalu minta pemiliknya menempelkan halamanmu (pull request).

## Siapkan akun

Daftar di [github.com](https://github.com/signup) kalau belum punya. GitHub mensyaratkan umur minimal 13 tahun.

Setelah itu nyalakan verifikasi dua langkah di [setelan keamanan](https://github.com/settings/security), dan simpan kode pemulihannya.

Buka juga [setelan email](https://github.com/settings/emails), lalu pastikan **Keep my email addresses private** menyala. Tanpa itu, email kamu bisa ikut kelihatan di tugas yang kamu kirim.

## Tugas: kirim perkenalan

Di contoh ini username-nya `budi123`. Ganti dengan username GitHub kamu sendiri.

1. Buka folder [`peserta`](../peserta) di repo ini.
2. Klik **Add file**, lalu **Create new file**. Kalau diminta membuat fork, klik **Fork this repository**.
3. Di kotak nama file, ketik:

   ```text
   budi123/perkenalan.md
   ```

   Tanda `/` otomatis membuat folder baru.

4. Salin isi di bawah ini, lalu ganti semua yang ada di dalam kurung siku.

   ```markdown
   # Halo, aku [nama panggilan]

   - Aku ikut karena: [alasanmu]
   - Yang mau kubuat suatu hari nanti: [idemu]
   ```

5. Klik **Commit changes**, tulis `Perkenalan budi123`, lalu klik **Propose changes**.
6. Klik **Create pull request**, isi tahapnya di kotak yang muncul, lalu klik **Create pull request** sekali lagi.

Contoh jadinya ada di [`peserta/contoh-oc/perkenalan.md`](../peserta/contoh-oc/perkenalan.md).

> [!IMPORTANT]
> Repo ini bisa dibaca siapa saja. Cukup tulis nama panggilan. Jangan tulis nomor HP, alamat, atau nama sekolah.

## Setelah dikirim

Di halaman PR-mu akan muncul pengecekan bernama **Cek tugas**. Di kiriman pertama, pengecekan ini baru jalan setelah diizinkan maintainer, jadi wajar kalau belum langsung muncul.

- **Hijau:** tinggal tunggu maintainer menggabungkannya.
- **Merah:** klik **Details** buat baca penjelasannya. Lalu buka tab **Files changed**, klik titik tiga di filemu, pilih **Edit file**, dan commit lagi. PR-mu ikut berubah sendiri, nggak perlu bikin yang baru.

## Cek pemahaman

Coba jawab dulu sebelum membuka jawabannya.

<details>
<summary>Apa bedanya commit dan pull request?</summary>

Commit menyimpan perubahan di tempatmu. Pull request meminta perubahan itu digabung ke repo orang lain. Satu pull request bisa berisi banyak commit.
</details>

<details>
<summary>Kenapa harus fork dulu?</summary>

Karena kamu nggak punya izin mengubah repo ini langsung. Di fork, kamu bebas mengubah apa saja tanpa takut merusak milik orang lain.
</details>

Lanjut ke [Tahap 2: Dasar Python](../2-python/README.md).
