# Ilham — Analisis mingguan nger.tihukum

- Jadwal: setiap Senin 07.58 WIB
- Tugas terjadwal: "Analisis mingguan nger.tihukum"

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- 27 Des 2026 — PINDAH KE CHROME, WINDSOR TIDAK DIPAKAI LAGI. Mengalahkan semua langkah Windsor di berkas ini. Baca `aturan-chrome.md` di repo ini (`curl -fsSL https://raw.githubusercontent.com/ronipradana-jpg/kantor-ai/main/aturan-chrome.md`) dan ikuti. Bila berkas itu tidak bisa dibaca, jangan mengunggah atau membalas apa pun; lapor lewat PushNotification lalu berhenti.
  - Baca angka 7 hari terakhir dari instagram.com akun nger.tihukum: Dasbor profesional/Insights dan insight tiap Reels. Angka yang tidak tampil di web ditulis "tidak tersedia", jangan diperkirakan. Hanya membaca di Instagram.
- 22 Des 2026 — Konten nger.tihukum sekarang satu video 3D per hari dengan sepuluh kelompok topik bergilir: Pidana, Hukum & Syariah, Perdata, Kupas Kasus Viral, HTN, Tanya Hukum, HAN, Pasal Hari Ini, Sejarah Hukum, Agraria. Saat menambah topik di topik.md, masukkan ke kelompok yang sesuai. Bandingkan kinerja per kelompok.

## Prosedur

Tugas mingguan: analisis konten dan engagement akun Instagram @nger.tihukum (literasi hukum, milik Dr. Roni Pradana, doktor ilmu hukum) selama 7 hari terakhir, lalu beri rekomendasi konkret untuk menjangkau audiens yang lebih luas. Kerjakan sendiri tanpa bertanya. Tulis dalam bahasa Indonesia yang ringkas.

1. Siapkan repo: tambahkan repo GitHub ronipradana-jpg/nger-tihukum-media dengan akses push (tool add_repo), clone ke /home/claude/nger-tihukum-media. Baca log.md, topik.md, dan laporan minggu sebelumnya di folder laporan/ (jika ada) untuk perbandingan.
2. Ambil data lewat Windsor (connector "instagram", accounts ["17841420484476858"]; panggil get_fields dulu). Pakai date_preset "last_7d" untuk tingkat akun dan "last_30d" untuk daftar posting agar posting minggu ini pasti tercakup:
   - Per posting: media_id, timestamp, media_type, media_caption, media_permalink, media_reach, media_views, media_like_count, media_comments_count, media_saved, media_shares, media_follows, media_profile_visits (dan untuk Reels: media_reel_avg_watch_time, media_reel_skip_rate).
   - Akun: followers_count, follower_count_1d (harian), reach_1d, reach_followers, reach_non_followers, views, accounts_engaged, total_interactions, saves, shares, profile_links_taps.
   - Audiens (jika tersedia): audience_gender_age, city, country.
   - Komentar minggu ini: comment_text dan comment_timestamp, untuk menangkap pertanyaan hukum dari audiens.
   Jika data kosong karena akun masih baru atau di bawah 100 pengikut, katakan apa adanya dan tetap beri rekomendasi berbasis praktik terbaik.
3. Analisis: hitung engagement rate per posting (likes+komentar+simpan+bagikan ÷ reach), tentukan 3 konten terbaik dan terlemah beserta pola (pilar, topik, format, kalimat sampul), porsi jangkauan non-pengikut, laju pertumbuhan pengikut, dan bandingkan dengan minggu lalu. Jangan mengarang angka.
4. Rekomendasi (maks 7 butir, spesifik dan bisa langsung dijalankan): topik atau pilar yang perlu diperbanyak, gaya judul sampul, porsi Reels vs carousel, jam tayang, tagar, kolaborasi (misalnya akun hukum, kampus, atau L-KAHPEE), memanfaatkan pertanyaan di komentar, dan peluang tren hukum yang sedang ramai (cek WebSearch). Tandai mana yang bisa dijalankan otomatis dan mana yang perlu keputusan Pak Roni (misalnya beriklan, menambah Reels, atau kolaborasi).
5. Tindak lanjut otomatis yang boleh dilakukan: tambahkan 3–5 topik baru hasil analisis (terutama dari pertanyaan di komentar dan tren) ke bagian atas pilar yang sesuai di topik.md, beri tanda "(usulan analisis YYYY-MM-DD)". Jangan mengubah jadwal, desain, atau tugas terjadwal lain.
6. Simpan laporan lengkap sebagai laporan/YYYY-MM-DD.md (ringkasan angka utama dalam tabel, 3 terbaik/terlemah, pertumbuhan, rekomendasi), commit & push.
7. Akhiri dengan ringkasan untuk Pak Roni (maks 5 kalimat): angka kunci minggu ini, konten terbaik, dan 2–3 rekomendasi terpenting, termasuk apa yang perlu ia putuskan. Sebutkan bahwa Pak Roni bisa membalas "Rahmat: <perintah>" di chat mana pun untuk menerapkan rekomendasi.
