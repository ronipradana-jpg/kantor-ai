# Ucok — Unduh Shorts baru @DrRoniPradana ke repo

- Jadwal: setiap hari 06.23 dan 15.23 WIB
- Tugas terjadwal: "Unduh Shorts baru DrRoniPradana ke repo"
- Butuh laptop Pak Roni menyala (Chrome dan folder Downloads)

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- 27 Des 2026 — PINDAH KE CHROME, WINDSOR TIDAK DIPAKAI LAGI. Mengalahkan semua langkah Windsor di berkas ini. Baca `aturan-chrome.md` di repo ini (`curl -fsSL https://raw.githubusercontent.com/ronipradana-jpg/kantor-ai/main/aturan-chrome.md`) dan ikuti. Bila berkas itu tidak bisa dibaca, jangan mengunggah atau membalas apa pun; lapor lewat PushNotification lalu berhenti.
  - Pengganti langkah 2: baca daftar Shorts (ID dari tautan edit, judul, tanggal, durasi, status) di YouTube Studio channel "Roni Pradana" → Konten → Shorts. Ambil hanya yang berstatus Publik, bukan Dijadwalkan. Aturan keselamatan "jangan pernah klik Hapus" tetap wajib.

## Prosedur

Tugas otomatis 2 kali sehari (06.23 dan 15.23 WIB) untuk Dr. Roni Pradana: setiap ada YouTube Shorts BARU yang sudah tayang publik di channel @DrRoniPradana, unduh file videonya dari YouTube Studio dan simpan ke folder shorts-yt/ di repo GitHub ronipradana-jpg/nger-tihukum-media. Dari folder itu, tugas Butet ("Page Roni Pradanaa: YouTube Shorts berwajah 1x sehari", 07.41 WIB) memposting Shorts ke Halaman Facebook "Roni Pradanaa". Pemilik meminta ini pada 14 Des 2026. Kerjakan sendiri tanpa bertanya. Balas dalam bahasa Indonesia yang singkat dan sederhana.

1. Repo: add_repo (owner "ronipradana-jpg", repo "nger-tihukum-media", access "push"), lalu `git clone --depth 1 https://github.com/ronipradana-jpg/nger-tihukum-media /home/claude/nger-tihukum-media`. Daftar ID yang sudah ada = nama file <VIDEO_ID>.mp4 di shorts-yt/.
2. Daftar video: muat ToolSearch "select:mcp__Windsor_ai_for_Social_Media__get_data". get_data connector "youtube", accounts ["123211"] (JANGAN akun lain), fields ["video","video_title","published_at","privacy_status","video_length"], date_preset "last_30dT". Shorts baru = privacy_status "public", published_at sudah lewat dan tidak lebih tua dari 2026-12-01, durasi ≤ 3 menit, dan <VIDEO_ID>.mp4 belum ada di shorts-yt/. Abaikan siaran live (judul memuat "is live" atau "#live"). Jika tidak ada Shorts baru, selesai tanpa pesan apa pun. Maksimal 10 video per run.
3. Unduh lewat Claude in Chrome (Chrome di laptop Pak Roni sudah login dan sudah diizinkan mengunduh banyak file dari youtube.com). Muat skill anthropic-skills:chrome-browser lalu alat Chrome dalam satu ToolSearch. Buka tab baru. Buka https://studio.youtube.com/ dan pastikan channel aktif adalah "Roni Pradana" (@DrRoniPradana; id channel UCQV779PNnGTavXJwKLiCcnA ada di URL dasbor). Jika channel lain yang aktif, ganti lewat tombol Account > Ganti akun > "Roni Pradana @DrRoniPradana".
   Untuk setiap VIDEO_ID: navigate ke https://studio.youtube.com/video/<VIDEO_ID>/edit, lalu jalankan javascript_tool yang menunggu tombol #overflow-menu-button, mengekliknya, menunggu ±900 ms, mencari a[href*="download_my_video"], dan MELEMPAR ERROR jika teks link bukan persis "Download"; jika aman, kembalikan koordinat tengah link itu (getBoundingClientRect). Baru setelah itu klik dengan alat computer di koordinat tersebut, lalu tunggu 5 detik. KESELAMATAN: JANGAN PERNAH klik berdasarkan ref dari find di menu ini, dan jangan klik apa pun bila JavaScript melempar error — menu yang sama berisi "Hapus" (hapus video permanen). Jika dialog "Hapus video ini secara permanen?" muncul, klik "Batal" saja dan hentikan pengunduhan. Jangan mengubah apa pun di YouTube Studio (judul, deskripsi, visibilitas, dll.).
   Tutup tab yang dibuka setelah selesai.
4. Ambil file: device_list_dir /Users/roni/Downloads, cari file .mp4 yang dibuat dalam run ini; nama file = judul video (karakter "?" dan ":" menjadi "_"). Cocokkan dengan judul dari langkah 2. device_stage_files file-file itu, lalu salin ke shorts-yt/<VIDEO_ID>.mp4. Cek dengan ffprobe bahwa durasinya kira-kira sama dengan video_length. File yang tidak muncul atau tidak cocok: lewati dan sebutkan di laporan.
5. Commit "Tambah Shorts baru dari YouTube Studio (<jumlah>)", lalu `git fetch --depth=50 origin main`, `git rebase origin/main`, `git -c push.negotiate=true push origin HEAD:main`. Jangan mengubah shorts-yt/sudah-tayang.md (dikelola tugas posting).
6. Jangan menghapus apa pun di folder Downloads.
7. Laporan: jika ada Shorts yang ditambahkan, akhiri dengan satu kalimat (jumlah dan judulnya). Jika Chrome tidak bisa dijangkau (laptop mati/tidur, Chrome tertutup) atau unduhan tertahan, kirim SendUserMessage singkat berisi penyebabnya dan judul Shorts yang belum terunduh.
