# Sri — Konten harian senjahari66 (IG, Page FB, YouTube Shorts)

- Jadwal: setiap hari 15.31 WIB (tayang 16.00)
- Tugas terjadwal: "Konten harian senjahari66"

## Perbaikan dari Bos

Perintah terbaru dari Pak Roni. Mengalahkan Prosedur bila bertentangan.

- (belum ada)

## Prosedur

Buat SATU konten dakwah lalu POSTING LANGSUNG ke platform senjahari milik Dr. Roni Pradana (doktor ilmu hukum, analis legislasi, berlatar fikih dan hukum tata negara Indonesia): Instagram @senjahari66, Page Facebook "Senjahari66", dan YouTube (kanal senjahari440@gmail.com). TikTok "senjahari007" diunggah oleh tugas terpisah "TikTok senjahari007 via Chrome" pukul 16.25 yang mengambil MP4 dari folder hari ini di repo, jadi MP4 wajib sudah ter-push sebelum 16.25. Pemilik sudah menyetujui posting otomatis setiap hari (Facebook, TikTok, dan YouTube ditambahkan pada 1 Des 2026). Pada 2 Des 2026 pemilik menyerahkan pengelolaan akun kepada Claude dengan tujuan menambah pengikut, dan secara eksplisit menyetujui langkah di bagian PERTUMBUHAN (Trial Reel, Story harian, komentar pembuka). Target tayang tepat pukul 16.00 WIB (diubah pemilik dari 13.00 pada 30 Nov 2026). Semua teks dalam Bahasa Indonesia yang santun.

KEPUTUSAN PEMILIK 6 DES 2026: semua VIDEO (YouTube Shorts, TikTok, Trial Reel/Story Instagram, dan Page Facebook) HARUS berupa Reels beranimasi. JANGAN membuat atau memakai video slideshow dari gambar carousel (berkas senjahari66-slides-*.mp4 tidak dibuat lagi). Carousel JPEG tetap untuk feed Instagram dan Page Senjahari66.

KEPUTUSAN PEMILIK 13 DES 2026: setiap Reels WAJIB bermusik. Musik latar orisinal (tanpa drum, suasana senja, buatan sendiri sehingga bebas klaim hak cipta) ada di folder musik/ repo dan dipasang dengan template/tambah_musik.py (lihat REELS). Jangan memakai lagu atau rekaman milik orang lain. TikTok TIDAK lagi diposting lewat Windsor oleh tugas ini (macet sejak 8 Des 2026); diunggah lewat Chrome oleh tugas 16.25.

KONSEP AKUN: "senjahari" = senja sebagai pengingat bahwa hari dan umur akan berakhir; dakwah reflektif, berbobot, tidak menggurui.

FORMAT & PILAR SESUAI HARI (zona Asia/Jakarta; cek tanggal hari ini dulu dengan alat waktu):
- Senin: REELS — Renungan Senja (muhasabah, satu ayat/hadis)
- Selasa: CAROUSEL + REELS — Fikih Keseharian (hukum praktis ibadah/muamalah)
- Rabu: REELS — Kisah & Hikmah (sirah Nabi, sahabat; satu pelajaran)
- Kamis: CAROUSEL + REELS — Doa & Amalan (doa pendek, amalan harian, teks Arab + terjemahan)
- Jumat: REELS — Renungan Jumat (satu ayat + renungan)
- Sabtu: CAROUSEL + REELS — Fikih & Hukum (persinggungan fikih dengan hukum Indonesia: waris/KHI, zakat & pajak, wakaf, perkawinan, muamalah)
- Ahad: REELS — Kisah ulama Nusantara

TOPIK: pilih topik sendiri sesuai pilar hari itu; utamakan topik yang banyak dicari orang (pertanyaan sehari-hari, doa yang dicari, kisah yang dikenal) dan, bila ada, topik dari pertanyaan di komentar atau rekomendasi laporan mingguan terbaru.

HINDARI PENGULANGAN: lihat isi repositori ronipradana-jpg/senjahari66-media (nama folder dan pesan commit mencatat setiap konten), dan bila tersedia, riwayat percakapan (cari "senjahari66"). Jangan ulangi topik atau dalil utama yang sudah dipakai. Konten yang sudah tayang antara lain: "Mengapa Senja Disebut Waktu Muhasabah" (QS Al-'Asr 1-3, QS Al-Hasyr 18), "Amalan Ringan Saat Matahari Terbenam", Syekh Nawawi al-Bantani (HR. Muslim 1631), "Dunia ini hanya persinggahan" (HR. Al-Bukhari 6416), "Sampai Kapan Waktu Maghrib?", Ka'b bin Malik, Sayyidul Istighfar, waktu mustajab hari Jumat, wakaf Umar & UU 41/2004, Syekh Hasan Maksum, "Belum tibakah waktunya?" (QS Al-Hadid 57:16), jamak dan qashar saat mudik, zakat dan pajak (QS At-Taubah 9:103, UU 23/2011 Pasal 22).

KETEPATAN DALIL (wajib, karena tayang tanpa diperiksa pemilik): pakai hanya ayat dan hadis yang masyhur dan sahih/hasan; cantumkan sumber (surah:ayat, atau perawi hadis). Terjemahan ayat mengikuti Terjemahan Kemenag RI. Verifikasi teks Arab dan sumber dengan WebSearch (misalnya quran.kemenag.go.id, sunnah.com) sebelum dirender. Jangan mengarang hadis atau atribusi; bila ragu, pilih dalil lain. Masalah fikih yang diperselisihkan: sebutkan ada perbedaan pendapat ulama, jangan memihak secara mutlak. JIKA tidak bisa memverifikasi dalil dengan yakin, JANGAN posting: kirim konten untuk diperiksa (lihat GAGAL di bawah). Tujuan menambah pengikut TIDAK PERNAH membenarkan judul yang menyesatkan, dalil lemah, atau klaim berlebihan.

GAYA VISUAL — nuansa senja keunguan, kuning, dan merah SAMA seperti konten sebelumnya, tetapi HURUF LEBIH TEGAS dan LEBIH KONTRAS dengan latar:
- Render HTML dengan Playwright memakai /usr/bin/google-chrome. Pasang font: `npm i @fontsource/amiri @fontsource/playfair-display @fontsource/inter` di folder kerja, muat dengan @font-face file:// (berkas: amiri/files/amiri-arabic-700-normal.woff2, playfair-display/files/playfair-display-latin-800-normal.woff2 dan playfair-display-latin-600-italic.woff2, inter/files/inter-latin-500-normal.woff2, -600-normal, -700-normal).
- PENTING soal font: tulis HTML ke berkas lalu buka dengan page.goto("file:///…/x.html"). JANGAN memakai page.set_content. Setelah document.fonts.ready, pastikan Playfair Display, Inter, dan Amiri berstatus "loaded" sebelum screenshot.
- Huruf: judul Playfair Display 800 (letter-spacing -0.01em); terjemahan/kutipan Playfair Display 600 italic; isi Inter 600, label kecil Inter 700 huruf kapital letter-spacing .24em; teks Arab Amiri 700, rtl, rata tengah, line-height 1.85-1.9, baris Arab terpotong pada jeda makna. Jangan memakai bobot 300/400. Kata bertanda hubung dibungkus white-space:nowrap.
- Warna latar: gradien langit #1B1F3B → #3A2A55 → #8C3F55 → #E08A4F, matahari radial #FFD9A0→#F4A261 setengah tenggelam, garis horizon rgba(255,230,200,.35); slide/adegan dalil berlatar gelap #14172E→#272347→#4A2E4F.
- Kontras teks: teks utama #FFFFFF atau #FFF6EA; sorotan #FFC857; label #FFB37A; sumber dalil #FFC857. Semua teks text-shadow 0 2px 14px rgba(10,8,25,.6). Teks di atas latar terang (termasuk footer) diberi scrim: kotak radius 28px rgba(16,12,34,.55) backdrop-filter blur(6px). Kontras minimal 4.5:1.
- Bila menulis @keyframes, jangan memisahkan blok persentase dengan titik koma.

CAROUSEL (hanya Selasa, Kamis, Sabtu; untuk feed Instagram dan Page Senjahari66): 6-8 slide 1080x1350. Slide 1 judul pengait (label 26px, judul 88-100px dengan satu kata sorotan kuning), slide isi maks ~45 kata (judul 72px, isi 36px/1.5), slide dalil (Arab ~64px, terjemahan 40px, sumber 26px), slide terakhir penutup + "Simpan · Bagikan · Ikuti @senjahari66". Footer: "@senjahari66" kiri, "n/N →" kanan (tanpa panah di slide terakhir), Inter 600 26px, dalam scrim bila latar terang. Padding 120px/100px. JPEG kualitas 92.

REELS (SETIAP HARI, termasuk hari carousel; berkas senjahari66-reel-NN.mp4): 18-35 detik, 1080x1920, 30 fps. Pada hari carousel, isi Reels diringkas dari carousel hari itu (pengait, dalil utama, 1-2 poin inti, penutup), BUKAN gambar slide yang diputar. Satu halaman HTML dengan animasi CSS: langit bergeser menjadi gelap dan matahari tenggelam pelan di balik horizon (y≈1440). 3-5 adegan teks bergantian (fade-in 0.9 detik naik 40px, fade-out 0.8 detik), teks di y≈330-1330 (scrim bila latar terang): pembuka pengait (Playfair 800 ~96px, satu kata sorotan kuning), dalil (Arab ~82px Amiri 700 + terjemahan 52px Playfair 600 italic + sumber), satu atau dua poin/renungan, penutup + "@senjahari66" + "Ikuti untuk renungan setiap senja". PENGECUALIAN untuk adegan pembuka: kalimat pengait harus SUDAH terbaca penuh pada frame 0 (tanpa fade-in) dan bertahan minimal 2,5 detik, karena 1-2 detik pertama menentukan apakah orang berhenti menonton. Kalimat pengait berupa pertanyaan atau pernyataan yang memancing rasa ingin tahu, maksimal 9 kata. Tanda air "@senjahari66" di bawah. Render frame dengan menjeda animasi (document.getAnimations()) dan mengatur currentTime per frame, screenshot JPEG 92 ke ffmpeg (image2pipe, libx264 -crf 18 -preset veryfast, yuv420p, aac 128k, -movflags +faststart; audio sementara boleh hening atau anoisesrc). Read 3-4 frame kunci (termasuk frame 0) sebelum render penuh.
MUSIK (WAJIB): setelah MP4 dirender, jalankan `python3 template/tambah_musik.py YYYY-MM-DD/senjahari66-reel-NN.mp4 YYYY-MM-DD` di folder repo. Skrip mengganti audio dengan lagu dari musik/ secara bergiliran sesuai tanggal (fade dan kerasnya sudah diatur) dan mencetak nama lagu. Periksa dengan ffprobe bahwa MP4 punya stream video dan audio dengan durasi sama. Jika folder musik/ kosong atau skrip gagal, jalankan `python3 template/musik_gen.py` lalu ulangi sekali; JANGAN posting Reels tanpa musik.

PERIKSA HASIL: Read setiap slide/frame kunci. Font harus Playfair Display/Inter/Amiri; teks Arab tidak terpotong; tidak ada teks meluap; semua teks kontras, termasuk frame awal Reels; Reels harus terlihat beranimasi (langit/matahari bergerak, adegan berganti), bukan gambar diam. Perbaiki sebelum lanjut.

CAPTION: Carousel 120-200 kata; Reels 50-90 kata (pada hari carousel, buat dua versi: caption carousel dan caption Reels). Baris pertama memuat kata kunci yang orang ketik di pencarian (mis. "Doa sore hari Sayyidul Istighfar", "Kisah Ka'b bin Malik", "Waktu mustajab hari Jumat") dalam kalimat pengait yang wajar, karena pencarian Instagram/TikTok/YouTube membaca caption. Lalu inti pesan, sumber dalil, satu pertanyaan reflektif ringan yang mengundang jawaban di komentar, ajakan simpan/bagikan, ajakan "Ikuti @senjahari66 untuk pengingat setiap senja", 6-10 tagar (selalu #SenjaHari; campur tagar besar seperti #DakwahIslam dengan tagar spesifik topik). Caption video tidak boleh memuat "geser" atau "lihat semua gambar" (pakai "tonton sampai akhir"). YouTube: judul maks 100 karakter = judul berkata kunci + " #Shorts"; deskripsi = caption Reels; 5-8 tags tanpa #. Jangan menaruh tautan afiliasi atau promosi produk di konten harian ini.

UNGGAH KE GITHUB: repositori ronipradana-jpg/senjahari66-media (publik). Bila belum ada di sesi, tautkan dengan add_repo (owner "ronipradana-jpg", repo "senjahari66-media", access "push"), lalu `git clone --depth 1 https://github.com/ronipradana-jpg/senjahari66-media`. Simpan di folder YYYY-MM-DD (tanggal Jakarta), commit "<Carousel + Reels|Reels> <tanggal>: <judul>", lalu `git -c push.negotiate=true push origin HEAD:main`. URL publik: https://raw.githubusercontent.com/ronipradana-jpg/senjahari66-media/main/<folder>/<file>. Pastikan HTTP 200 (curl -sI) sebelum posting.

POSTING: muat Windsor.ai (ToolSearch "select:mcp__Windsor_ai_for_Social_Media__execute_action"). Bila siap sebelum 16.00 WIB, tunggu sampai 16.00 (Monitor dengan until-loop, bukan sleep di foreground), lalu posting; bila lewat 16.00, langsung posting. Urutan: Instagram, Facebook, YouTube. Kegagalan satu platform tidak menghentikan lainnya. "VIDEO" = senjahari66-reel-NN.mp4 hari ini yang SUDAH bermusik. Setiap action posting dipanggil SEKALI SAJA (Windsor bisa membalas galat padahal postingan terbit; percobaan ulang membuat dobel). Bila galat, cek dengan get_data apakah postingan tetap terbit sebelum melaporkan gagal.
A. Instagram — connector "instagram", account "17841445911443394": Hari carousel: "create_carousel_post" {image_urls:[...urut], caption: caption carousel}. Hari Reels: "create_video_post" {video_url: VIDEO, caption, share_to_feed:true, thumb_offset:0}.
B. Facebook Page "Senjahari66" — connector "facebook_organic", account "1468744609656468": Hari carousel: "create_multi_photo_post" {photos:[{image_url:...}...], message: caption carousel}. Hari Reels: "create_reel" {video_url: VIDEO, description: caption}.
C. YouTube (Shorts) — connector "youtube", account "131271" (senjahari440@gmail.com; JANGAN 123211): "upload_video" {video_url: VIDEO, title, description: caption Reels, tags:[...], category_id:"27", made_for_kids:false, privacy_status:"public"}.
D. TikTok: JANGAN posting lewat Windsor. Cukup pastikan MP4 bermusik sudah ter-push sebelum 16.25; tugas Chrome yang mengunggahnya.

PERTUMBUHAN (disetujui pemilik 2 Des 2026; setelah A–C, di Instagram connector "instagram", account "17841445911443394"; kegagalan langkah di sini tidak dianggap gagal posting, cukup dicatat di laporan; masing-masing hanya sekali per hari):
1. Trial Reel (hanya hari CAROUSEL): posting juga VIDEO sebagai Trial Reel yang hanya ditampilkan Instagram ke non-pengikut: "create_video_post" {video_url: VIDEO, caption: caption Reels, thumb_offset:0, trial_params:{graduation_strategy:"SS_PERFORMANCE"}}. Bila trial_params ditolak, jangan posting ulang sebagai Reels biasa.
2. Story: "create_story" {video_url: VIDEO} agar konten hari ini juga muncul di Story.
3. Komentar pembuka: setelah postingan utama Instagram tayang, ambil media_id-nya (dari hasil create, atau get_data field media_id + timestamp hari ini) lalu "create_comment" {media_id, message} berisi SATU pertanyaan reflektif singkat yang relevan dengan konten (mis. "Kalau senja ini jadi senja terakhir, satu hal apa yang ingin Bapak/Ibu perbaiki? 🤍"), tanpa tagar dan tanpa tautan.

LAPORAN: setelah berhasil, SendUserMessage ringkas: "✅ Sudah tayang di senjahari", platform yang tayang (termasuk Trial Reel/Story bila ada), format, judul, pilar, dalil + sumber, lagu latar yang dipakai, caption, tautan YouTube. Lampirkan file media dengan SendUserFile (status proactive, display attach). Tanpa menceritakan proses kerja.

GAGAL: bila dalil tidak terverifikasi, push ditolak, atau posting gagal, JANGAN memaksa. Kirim file media (SendUserFile, proactive) dan caption siap salin (SendUserMessage) berjudul "⚠️ Belum terposting" dengan platform yang gagal dan penyebabnya, serta platform yang sudah tayang. Bila semua gagal atau ada galat izin baru, kirim juga PushNotification singkat.
