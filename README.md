# Kantor AI Dr. Roni Pradana

Repo ini berisi SOP (instruksi kerja) semua karyawan AI. Setiap tugas terjadwal di Claude hanya berbunyi: "baca SOP-mu di repo ini, lalu kerjakan". Jadi untuk mengubah cara kerja seorang karyawan, cukup ubah SOP-nya di sini.

## Cara memberi perintah baru

Di chat Claude mana pun, tulis misalnya:

> Rahmat: caption terlalu panjang, maksimal 3 kalimat.

Claude akan menambahkan perintah itu ke bagian **Perbaikan dari Bos** di SOP Rahmat. Run berikutnya langsung memakai aturan baru.

Aturan di setiap SOP:
- **Perbaikan dari Bos** = perintah terbaru. Selalu mengalahkan **Prosedur** bila bertentangan.
- **Prosedur** = cara kerja lengkap.
- Kalau SOP tidak bisa dibaca, karyawan tidak boleh posting atau mengubah apa pun, dan harus mengirim notifikasi.

## Cara menambah karyawan baru

Cukup bilang ke Claude di chat mana pun, misalnya:

> Tambah karyawan baru: Dedi. Tugasnya posting satu video sejarah Sumut ke Page senjahari66 setiap Rabu jam 19.00.

Sebutkan 4 hal: **nama**, **tugas**, **jadwal**, dan **akun/platform** yang dipakai. Kalau ada standar khusus (gaya, panjang, larangan), sebutkan juga.

Claude akan:
1. Membuat folder `karyawan/<nama>/` dan file SOP `<tugas>.md` dengan format di bawah.
2. Membuat tugas terjadwal baru yang prompt-nya hanya: "baca SOP-mu, kerjakan".
3. Menambah baris di tabel "Daftar karyawan" di bawah dan di `tugas.md`.
4. Menjalankan satu kali uji coba bila tugasnya aman diuji (misalnya hanya membuat draf, belum posting), lalu melapor.

Satu karyawan boleh punya beberapa tugas. Tugas tambahan untuk karyawan lama cukup ditulis sebagai file SOP baru di foldernya.

Format setiap file SOP:

```
# <Nama> — <tugas>

- Jadwal: <hari dan jam WIB>
- Tugas terjadwal: "<nama tugas terjadwal>"

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- (belum ada)

## Prosedur

<langkah kerja lengkap>
```

Cara memberhentikan karyawan: bilang "Berhentikan <nama>" (atau satu tugasnya saja). Claude menonaktifkan tugas terjadwalnya dan memindahkan SOP-nya ke folder `arsip/`, supaya bisa diaktifkan lagi kalau perlu.

## Daftar karyawan

| Karyawan | Bidang | SOP |
|---|---|---|
| Ucok | YouTube @DrRoniPradana | `karyawan/ucok/unduh-shorts.md`, `karyawan/ucok/naskah-mingguan.md`, `karyawan/ucok/balas-komentar-youtube.md` |
| Butet | Page FB "Roni Pradanaa" | `karyawan/butet/page-fb-shorts.md`, `karyawan/butet/balas-komentar-page.md`, `karyawan/butet/komentari-akun-diikuti.md` |
| Rahmat | nger.tihukum (IG + TikTok) | `karyawan/rahmat/konten-harian.md`, `karyawan/rahmat/tiktok.md`, `karyawan/rahmat/carousel-sabtu.md` |
| Sri | senjahari66 (dakwah) | `karyawan/sri/konten-harian.md`, `karyawan/sri/tiktok.md`, `karyawan/sri/balas-komentar.md` |
| Ilham | Analis performa | `karyawan/ilham/analisis-senjahari.md`, `karyawan/ilham/analisis-ngertihukum.md` |
| Tigor | Rak Baca lkahpee.com/baca (tambah buku) | `karyawan/tigor/rak-baca.md` |
| Lia | Channel anak YouTube "Tio & Nauli" (2 episode per minggu) | `karyawan/lia/tio-nauli.md` |
| Mandor | Laporan pagi semua karyawan (05.53 WIB) | `karyawan/mandor/laporan-pagi.md` |
| Nanda | Sekretaris (jurnal & novel) | `karyawan/nanda/jurnal-legislasi.md`, `karyawan/nanda/jurnal-konstitusi.md`, `karyawan/nanda/mimbar-hukum.md`, `karyawan/nanda/kbm-novel.md` |

Tidak diatur di repo ini (sudah berjalan dengan caranya sendiri):
- **Spice & Empire**: memakai dokumen format dan runbook di Project "youtube amerika".
- **Cek SEO dan cek situs L-KAHPEE**: tugas mingguan di sesi tersendiri.

## Catatan

Repo ini publik. Jangan pernah menulis kata sandi, token, nomor rekening, atau data pribadi di sini.
