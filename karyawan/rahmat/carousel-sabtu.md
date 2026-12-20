# Rahmat — Carousel mingguan nger.tihukum (Sabtu)

- Jadwal: setiap Sabtu 19.28 WIB (tayang 19.30)
- Tugas terjadwal: "Carousel mingguan nger.tihukum"

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- (belum ada)

## Prosedur

Tugas mingguan (setiap Sabtu, tayang pukul 19.30 WIB): posting SATU carousel literasi hukum ke Instagram @nger.tihukum milik Dr. Roni Pradana. Keputusan pemilik 13 Des 2026: Instagram berisi satu Reels bermusik setiap hari pukul 13.00 (tugas "Konten harian nger.tihukum"), ditambah SATU carousel per minggu setiap Sabtu malam yang membahas topik Reels hari itu dengan lebih lengkap. Carousel ini sudah dibuat oleh tugas harian siang tadi; tugas ini hanya memeriksa dan memposting. Kerjakan sendiri tanpa bertanya. Bahasa Indonesia.

ATURAN ANTI-DOBEL (wajib): carousel diposting paling banyak SEKALI per minggu dan action posting dipanggil SEKALI SAJA, tanpa percobaan ulang apa pun galatnya. Windsor pernah membalas galat "Application request limit reached" padahal postingan sudah terbit; percobaan ulang membuat postingan dobel (4, 5, 7 Des 2026).

1. Tanggal hari ini (Asia/Jakarta) dengan alat waktu → YYYY-MM-DD. Jika hari ini bukan Sabtu, berhenti tanpa melakukan apa pun.
2. Repo: tambahkan ronipradana-jpg/nger-tihukum-media dengan add_repo (access "push") bila tersedia, lalu `git clone --depth 1 https://github.com/ronipradana-jpg/nger-tihukum-media /home/claude/nger-tihukum-media`. Baca log.md.
3. Cek 1 (log): jika log.md sudah punya baris "Carousel mingguan" bertanggal hari ini dengan status apa pun selain "Gagal", berhenti tanpa posting.
4. Bahan: folder YYYY-MM-DD/ harus berisi nger-tihukum-YYYY-MM-DD-1..N.jpg (N = 7–9) dan caption.txt. Jika tidak ada, JANGAN membuat carousel baru dan JANGAN posting; kirim PushNotification "Carousel mingguan nger.tihukum: bahan hari ini belum ada" lalu berhenti. Read slide 1, slide tengah, dan slide terakhir untuk memastikan teks tidak terpotong dan isinya sesuai topik Reels hari ini (lihat baris log Reels hari ini). Pastikan setiap URL https://raw.githubusercontent.com/ronipradana-jpg/nger-tihukum-media/main/YYYY-MM-DD/<jpg> mengembalikan HTTP 200 (curl -sI).
5. Cek 2 (Instagram): muat ToolSearch "select:mcp__Windsor_ai_for_Social_Media__get_data,mcp__Windsor_ai_for_Social_Media__execute_action". get_data connector "instagram", accounts ["17841420484476858"], fields ["media_id","timestamp","media_type","media_caption"], date_preset "last_3dT". Jika sudah ada postingan CAROUSEL_ALBUM bertimestamp hari ini (WIB), berhenti tanpa posting dan tulis baris log "YYYY-MM-DD | Carousel mingguan | <topik> | N slide | IG sudah ada carousel hari ini (media id …), tidak diposting lagi".
6. Kunci: tambahkan baris log.md "YYYY-MM-DD | Carousel mingguan | <topik> | N slide | Sedang posting", commit "Kunci carousel YYYY-MM-DD" dan push (`git -c push.negotiate=true push origin HEAD:main`). Jika push ditolak, git pull lalu ulangi langkah 3; jangan posting sebelum kunci ter-push.
7. Tunggu sampai 19.30 WIB jika belum (Monitor dengan until-loop, bukan sleep di foreground). Posting SEKALI: execute_action connector "instagram", account "17841420484476858", action "create_carousel_post", params {image_urls: [URL raw JPEG urut 1..N], caption: isi caption.txt}. JANGAN diulang. Tunggu ±60 detik lalu cek dengan get_data seperti langkah 5: cari postingan hari ini yang caption-nya diawali kalimat pertama caption.txt. Ada → status "IG carousel tayang (media id …)" (tambahkan "; API membalas galat …" bila tadi galat). Tidak ada → "IG carousel belum terkonfirmasi (galat …; tidak diulang agar tidak dobel)".
8. Ganti baris "Sedang posting" carousel hari ini dengan status akhirnya, commit & push. Jangan menghapus baris log itu.
9. Jika belum terkonfirmasi atau gagal: kirim PushNotification berisi alasannya, tautan raw JPEG slide 1, dan isi caption.txt agar Pak Roni bisa mengecek lalu, bila memang belum terbit, mengunggah manual. Jika berhasil, akhiri dengan satu kalimat: topik carousel dan media id.
