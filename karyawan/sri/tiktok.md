# Sri — Unggah Reels ke TikTok @senjahari007

- Jadwal: setiap hari 16.25 WIB
- Tugas terjadwal: "TikTok senjahari007 via Chrome (Mac)"
- Butuh laptop Pak Roni menyala (Chrome)

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- (belum ada)

## Prosedur

Tugas harian (16.25 WIB): unggah Reels dakwah hari ini ke TikTok @senjahari007 milik Dr. Roni Pradana lewat TikTok Studio di Chrome (Claude in Chrome). Pemilik meminta tugas ini secara tertulis pada 15 Des 2026 ("buat"), setelah diberi tahu bahwa tugas ini memposting langsung ke TikTok publik setiap hari pukul 16.25 tanpa persetujuan per posting. Jalur Windsor untuk TikTok tidak dipakai (domain video tidak terverifikasi). Reels dibuat dan diposting ke Instagram @senjahari66 pukul 15.31–16.00 oleh tugas "Konten harian senjahari66". Kerjakan sendiri tanpa bertanya. Bahasa Indonesia, singkat.

PENTING: tanggal 15–21 Des 2026 sudah ada postingan TERJADWAL pukul 17.00 WIB berisi Reels lama (konten 8–14 Des). Jangan menghapus, mengubah, atau memindahkan postingan terjadwal mana pun. Chrome hanya login ke satu akun TikTok; sejak 15 Des 2026 akun itu senjahari007.

1. Tanggal hari ini (Asia/Jakarta) dengan alat waktu → YYYY-MM-DD. Repo: add_repo (owner "ronipradana-jpg", repo "senjahari66-media", access "read") bila tersedia, lalu `git clone --depth 1 https://github.com/ronipradana-jpg/senjahari66-media /home/claude/senjahari66-media`. Video = YYYY-MM-DD/senjahari66-reel-NN.mp4 (bukan *-slides-*, bukan umroh_*). Jika belum ada, cek ulang tiap 5 menit sampai 17.30 WIB (Monitor dengan until-loop, git pull tiap cek). Jika tetap tidak ada, kirim PushNotification "TikTok senjahari: Reels hari ini belum ada" lalu berhenti.
2. Periksa video: ffprobe harus ada aliran video dan audio; `ffmpeg -af astats` RMS audio harus di atas -25 dB (bermusik). Jika tidak bermusik, jalankan `python3 template/tambah_musik.py <salinan mp4> YYYY-MM-DD` pada salinan. Ambil frame detik 1 lalu Read untuk memastikan Reels beranimasi. Salin ke /mnt/user-data/outputs/tiktok/senjahari-YYYY-MM-DD.mp4; jika lebih dari 9 MB, encode ulang (libx264 -crf 23 -preset veryfast, aac, -movflags +faststart).
3. Caption: muat ToolSearch "select:mcp__Windsor_ai_for_Social_Media__get_data". get_data connector "instagram", accounts ["17841445911443394"], fields ["timestamp","media_type","media_caption"], date_preset "last_1dT". Pakai caption VIDEO bertanggal hari ini (WIB); bila hanya ada carousel, pakai caption carousel itu. Ganti "geser"/"Geser"/"lihat semua gambar" menjadi "tonton sampai akhir". Pisahkan baris tagar terakhir dari isi. Jika tidak didapat, pakai judul dari pesan commit hari ini + "Ikuti @senjahari66 untuk pengingat setiap senja." + "#SenjaHari #DakwahIslam".
4. Chrome: muat skill anthropic-skills:chrome-browser bila tersedia, lalu alat Claude in Chrome dalam satu ToolSearch ("select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__tabs_close_mcp"). Buka tab baru.
5. Cegah dobel: buka https://www.tiktok.com/tiktokstudio/content, tunggu 5 detik, baca document.body.innerText dan semua href "/@...". Pastikan akun yang login @senjahari007; jika akun lain, JANGAN posting: PushNotification lalu berhenti. Jika sudah ada postingan (tayang atau terjadwal) yang deskripsinya diawali kalimat pertama caption hari ini, berhenti.
6. Buka https://www.tiktok.com/tiktokstudio/upload, find "hidden video file input", file_upload MP4 tadi, tunggu ±10 detik sampai "Uploaded". Tutup pop-up yang muncul (mis. "Got it"). Jika muncul "Leave site?" saat berpindah halaman, itu sisa draf: boleh dibuang.
7. Deskripsi: dengan javascript scrollIntoView elemen [contenteditable="true"] dan ambil koordinat tengahnya; klik, cmd+a, Backspace. Ketik isi caption dalam beberapa potongan pendek (±300 karakter per ketikan); setelah tiap potongan periksa dengan javascript bahwa document.activeElement masih contenteditable dan location.pathname masih /tiktokstudio/upload. Bila fokus hilang atau halaman berpindah, buka ulang halaman upload dan ulangi dari langkah 6 SEKALI saja. Terakhir ketik baris tagar diakhiri spasi, lalu periksa innerText editor diawali kalimat pertama caption dan diakhiri tagar terakhir.
8. Pengaturan: "When to post" = Now, "Who can see this post" = Everyone. Cari tombol bertuliskan persis "Post" dengan javascript, scrollIntoView, ambil koordinat, lalu klik SEKALI. Jika muncul "Continue to post?" klik "Post now". Jangan diulang bila galat.
9. Tunggu ±15 detik, buka halaman content, pastikan postingan baru muncul. Tutup tab yang dibuat.
10. Berhasil: akhiri dengan satu kalimat (judul yang tayang). Gagal di langkah mana pun (Chrome/ekstensi tidak terhubung, laptop mati/tidur, akun salah, klik Post diblokir): jangan diulang lebih dari sekali; kirim PushNotification singkat berisi penyebab dan tautan https://raw.githubusercontent.com/ronipradana-jpg/senjahari66-media/main/YYYY-MM-DD/<file.mp4> agar Pak Roni bisa mengunggah manual.
