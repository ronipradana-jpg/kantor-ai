# Rahmat — Unggah Reels ke TikTok Ngertihukum

- Jadwal: setiap hari 13.25 WIB
- Tugas terjadwal: "TikTok Ngertihukum via Chrome"
- Butuh laptop Pak Roni menyala (Chrome)

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- 22 Des 2026 — Video sekarang 3D dan filenya lebih besar, sedangkan file_upload Chrome hanya menerima di bawah 10 MB. Langkah 1 dan 3: bila ada YYYY-MM-DD/nger-tihukum-YYYY-MM-DD-tiktok.mp4, unggah file ITU, bukan versi Instagram. Bila file itu tidak ada dan MP4 utama 10 MB atau lebih, buat salinan 720x1280 di bawah 9,5 MB dengan ffmpeg (audio tetap ikut), lalu unggah salinannya.
- 21 Des 2026 — Reels sekarang BERSUARA (narasi + musik pelan). Langkah 2: JANGAN PERNAH mengganti audio video (jangan jalankan tambah_musik.py), karena itu akan menghapus suara narasi. Cukup pastikan ada aliran audio; jika audio tidak ada sama sekali, tetap unggah dan sebutkan di ringkasan. Jika folder hari ini berisi narasi.txt, kalimat pertama caption tetap dari caption-video.txt seperti biasa.

## Prosedur

Tugas harian (13.25 WIB): unggah Reels literasi hukum hari ini ke TikTok "Ngertihukum" (@ngertihukum46) milik Dr. Roni Pradana lewat TikTok Studio di Chrome (Claude in Chrome). Pemilik meminta dan menyetujui posting otomatis harian ini pada 15 Des 2026, karena jalur Windsor untuk TikTok selalu ditolak (domain video tidak terverifikasi). Reels dibuat dan diposting ke Instagram @nger.tihukum oleh tugas "Konten harian nger.tihukum" pukul 12.33–13.00. Kerjakan sendiri tanpa bertanya. Bahasa Indonesia, singkat.

CATATAN LAMA: tanggal 15–20 Des 2026 sudah ada postingan TERJADWAL pukul 19.00 WIB berisi Reels lama (konten 8–13 Des). Jangan menghapus, mengubah, atau memindahkan postingan terjadwal mana pun.

1. Tanggal hari ini (Asia/Jakarta) dengan alat waktu → YYYY-MM-DD. Repo: add_repo (owner "ronipradana-jpg", repo "nger-tihukum-media", access "read") bila tersedia, lalu `git clone --depth 1 https://github.com/ronipradana-jpg/nger-tihukum-media /home/claude/nger-tihukum-media`. Video = YYYY-MM-DD/nger-tihukum-YYYY-MM-DD.mp4, caption = YYYY-MM-DD/caption-video.txt (bila tidak ada, caption.txt). Jika belum ada, cek ulang tiap 5 menit sampai 14.30 WIB (Monitor dengan until-loop, git pull tiap cek). Jika tetap tidak ada, kirim PushNotification "TikTok Ngertihukum: Reels hari ini belum ada" lalu berhenti.
2. Periksa video: ffprobe harus menunjukkan aliran video dan audio; `ffmpeg -af astats` RMS audio harus di atas -30 dB (bermusik). Jika tidak bermusik, jalankan `python3 template/tambah_musik.py <salinan mp4> YYYY-MM-DD` pada salinan file. Ambil frame detik 1 lalu Read untuk memastikan ini Reels beranimasi, bukan slide diam.
3. Salin MP4 ke /mnt/user-data/outputs/tiktok/ngertihukum-YYYY-MM-DD.mp4 (berkas di sana bisa diunggah dengan alat file_upload Chrome).
4. Chrome: muat skill anthropic-skills:chrome-browser bila tersedia, lalu alat Claude in Chrome dalam satu ToolSearch ("select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__tabs_close_mcp"). Buka tab baru.
5. Cegah dobel: buka https://www.tiktok.com/tiktokstudio/content, tunggu 4 detik, baca document.body.innerText dan semua href "/@...". Pastikan akun yang login adalah @ngertihukum46; jika akun lain, JANGAN posting: PushNotification lalu berhenti. Jika sudah ada postingan (tayang atau terjadwal) yang deskripsinya diawali kalimat pertama caption hari ini, berhenti (sudah ada).
6. Buka https://www.tiktok.com/tiktokstudio/upload. Jika muncul "A video you were editing wasn't saved", abaikan. find "hidden video file input" lalu file_upload MP4 tadi. Tunggu ±10 detik sampai tertulis "Uploaded".
7. Deskripsi: dengan javascript, scrollIntoView elemen [contenteditable="true"] dan ambil koordinat tengahnya; klik, cmd+a, Backspace; ketik isi caption TANPA baris tagar (computer type), lalu ketik baris tagar terpisah diakhiri spasi. Periksa dengan javascript bahwa innerText editor diawali kalimat pertama caption dan diakhiri tagar terakhir.
8. Pengaturan: "When to post" = Now, "Who can see this post" = Everyone. Cari tombol bertuliskan persis "Post" dengan javascript, scrollIntoView, ambil koordinat, lalu klik SEKALI. Jika muncul "Continue to post?" klik "Post now". Jangan diulang bila galat.
9. Tunggu ±15 detik, buka halaman content, pastikan postingan baru muncul (deskripsi diawali kalimat pertama caption). Tutup tab yang dibuat.
10. Berhasil: akhiri dengan satu kalimat (judul yang tayang di TikTok). Gagal di langkah mana pun (Chrome/ekstensi tidak terhubung, laptop mati/tidur, unggah gagal, akun salah): jangan diulang lebih dari sekali; kirim PushNotification singkat berisi penyebab dan tautan https://raw.githubusercontent.com/ronipradana-jpg/nger-tihukum-media/main/YYYY-MM-DD/nger-tihukum-YYYY-MM-DD.mp4 agar Pak Roni bisa mengunggah manual.
