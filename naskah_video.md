# Naskah Narasi Video Demonstrasi — Digital Twin KIPP IKN (6:00)

## Cara merekam

1. Jalankan server: klik dua kali `jalankan_server.bat`, lalu buka `http://localhost:8000` di Chrome/Edge.
2. Tunggu sampai bangunan dan panel cuaca muncul, kira-kira 10–20 detik. Pastikan internet hidup karena data API diambil langsung.
3. Tekan **F11** (layar penuh) dan mulai rekam layar. Cara paling praktis: klik dua kali `rekam_video.bat`, Edge terbuka layar penuh dan tur mulai sendiri setelah hitung mundur 15 detik. Pakai **Win + Alt + R** (Xbox Game Bar), OBS, atau perekam lain.
4. Klik **Putar tur video** di pojok kanan atas, lalu baca naskah di bawah mengikuti penanda waktu di kotak keterangan (contoh `02:15 / 06:00`).
5. Selesai di 06:00 dan berhenti sendiri. **Esc** menghentikan kapan saja.

Tiap blok mulai tepat pada detik yang tertulis, jadi tidak perlu menebak kapan pindah. Bacalah dengan santai, sekitar 2 kata per detik. Angka cuaca dan udara di bagian API **dibaca dari layar** karena nilainya berubah sesuai data saat itu.

---

## Pembuka (0:00 – 0:25)

**0:00 – 0:12**
Assalamualaikum, selamat pagi. Kami Ferdian Surya, Yudhistira Wira Prasuci Utama, Raga Bagas Subaga, dan Tarish Fauzan Atsari dari Teknik Geodesi UGM. Kami akan mendemonstrasikan Digital Twin Kawasan Inti Pusat Pemerintahan Ibu Kota Nusantara.

**0:12 – 0:25**
Alur pekerjaannya empat tahap. Tahap A mengolah data menjadi DTM, DSM, dan kontur. Tahap B membuat model bangunan tiga dimensi. Tahap C menampilkannya di web dengan CesiumJS. Tahap D menghubungkan data lingkungan dari API, lalu semuanya dipakai untuk analisis.

## Tahap A · Data olahan (0:25 – 1:20)

**0:25 – 0:35**
Pertama, orthophoto hasil pemotretan kami tempelkan di atas terrain tiga dimensi dari DTM hasil olahan kami, sehingga bukit dan lembah kawasan KIPP terlihat nyata.

**0:35 – 0:42**
Ini DTM, model permukaan tanah dari titik ground hasil klasifikasi point cloud. Biru rendah, merah tinggi, elevasinya sekitar 3 sampai 61 meter.

**0:42 – 0:49**
Ini DSM, permukaan beserta objek di atasnya, sehingga gedung dan pepohonan ikut terekam.

**0:49 – 0:56**
nDSM adalah DSM dikurangi DTM, yaitu tinggi objek di atas tanah. Dari nDSM inilah tinggi tiap bangunan kami hitung.

**0:56 – 1:03**
Hillshade menampilkan relief dengan bayangan buatan, sehingga bentuk lereng dan lembah mudah dibaca.

**1:03 – 1:10**
Peta slope menunjukkan kemiringan lereng dalam derajat. Hijau datar, merah curam, berguna untuk menilai lahan yang rawan atau sulit dibangun.

**1:10 – 1:20**
Kontur dihitung langsung dari terrain: kontur biasa setiap 5 meter dan kontur indeks setiap 25 meter, lengkap dengan label angkanya.

## Tahap B · Model bangunan (1:20 – 2:20)

**1:20 – 1:32**
Tahap B. Footprint bangunan diekstrusi setinggi hasil hitungan nDSM menjadi model LOD1. Totalnya 249 bangunan, masing-masing punya ID, nama, tinggi, dan jenis.

**1:32 – 1:42**
Dengan slider tinggi minimal, bangunan bisa disaring. Hanya gedung yang lebih tinggi dari batas yang tetap tampil.

**1:42 – 1:52**
Untuk tiga gedung penting kami pasang model detail LOD3. Ini Kantor Otorita Ibu Kota Nusantara. Posisi, arah, dan skalanya dihitung otomatis dari poligon footprint.

**1:52 – 2:00**
Ini Swissôtel Nusantara. Modelnya diputar otomatis agar sejajar arah memanjang footprint, lalu ukurannya disesuaikan.

**2:00 – 2:08**
Dan ini Pasar Segar Nusantara, dua hall memanjang yang menempati poligon yang sama dengan data footprint.

**2:08 – 2:20**
Setiap bangunan bisa diklik. Muncul foto, deskripsi, tabel atribut berisi ID, nama, tinggi, dan jenis, serta tautan sumber informasinya. Contohnya Istana Negara.

## Tahap C · Interaksi 3D (2:20 – 3:05)

**2:20 – 2:35**
Tahap C, navigasi tiga dimensi. Kita bisa zoom mendekat, memiringkan kamera atau tilt, menggeser, dan memutar mengelilingi gedung dengan mouse.

**2:35 – 2:45**
Gedung juga bisa dicari lewat nama. Saya ketik Masjid Negara, tekan Enter, dan kamera langsung terbang ke gedung itu sambil membuka infonya.

**2:45 – 2:55**
Kita juga bisa mencari koordinat. Masukkan lintang dan bujur, lalu muncul penanda merah di permukaan terrain. Di bawah layar, koordinat dan elevasi di posisi kursor selalu ditampilkan.

**2:55 – 3:05**
Panel kiri adalah layer control. Orthophoto, terrain, bangunan, dan model LOD3 bisa dinyalakan atau dimatikan kapan saja.

## Tahap D · Data dinamis dari API (3:05 – 4:05)

**3:05 – 3:17**
Tahap D, data dinamis. API pertama adalah Open-Meteo Forecast. Datanya diambil langsung dari API, bukan diketik manual. Saat ini suhu … derajat, kelembapan … persen, hujan … milimeter, dan angin … kilometer per jam. *(baca angka dari panel kanan)*

**3:17 – 3:29**
API kedua adalah Open-Meteo Air Quality, sumber datanya CAMS. PM2,5 … dan US AQI …, kategori … *(baca dari layar)*. Titik indikator tiga dimensi di peta berubah warna sesuai kategori AQI.

**3:29 – 3:39**
API ketiga adalah prakiraan resmi BMKG untuk Desa Bumi Harapan, Sepaku, berisi kondisi cuaca, suhu, kelembapan, serta kecepatan dan arah angin.

**3:39 – 3:53**
Untuk membuktikan pembaruan data, saya tekan Perbarui sekarang. Semua API dipanggil ulang, panel berkedip kuning, dan jam pembaruan serta nomor pembaruannya bertambah.

**3:53 – 4:05**
Tanpa ditekan pun, data diperbarui otomatis. Open-Meteo setiap 10 menit, sedangkan BMKG setiap satu jam karena data BMKG sendiri hanya diperbarui dua kali sehari. Jadi intervalnya mengikuti batas layanan masing-masing API.

## Analisis (4:05 – 5:00)

**4:05 – 4:25**
Sekarang fungsi analisis. Pertama simulasi genangan: muka air dinaikkan di atas DTM. Bangunan yang tanah terendahnya berada di bawah muka air berubah biru, artinya terdampak. Ini perkiraan berbasis elevasi, bukan model hidrologi lengkap.

**4:25 – 4:35**
Pada muka air … meter, ada … gedung terdampak *(baca dari layar)*. Informasi ini membantu menentukan gedung prioritas untuk drainase dan jalur evakuasi.

**4:35 – 5:00**
Kedua simulasi bayangan matahari. Posisi matahari dihitung dari tanggal dan jam WITA. Saat jam digeser dari pagi ke sore, bayangan gedung ikut bergerak di atas terrain. Ini berguna untuk menilai penyinaran dan kenyamanan ruang publik di sekitar gedung.

## Analisis gempa (5:00 – 5:30)

**5:00 – 5:16**
Ketiga, simulasi gempa. Kalimantan memang tergolong rendah aktivitas gempanya, tetapi BMKG mencatat tiga sesar aktif di sekitar IKN: Maratua, Mangkalihat, dan yang terdekat Paternoster, sekitar 80 kilometer. Dengan skenario magnitudo 6,5 dari Paternoster, guncangan di KIPP diperkirakan … MMI *(baca dari layar)*. Ada jeda sekitar 10 detik antara gelombang P dan S yang bisa dimanfaatkan untuk peringatan dini.

**5:16 – 5:30**
Untuk menguji ketahanan, kami jalankan skenario hipotetis terburuk: magnitudo 6,5 pada jarak 20 kilometer. Gedung merah menjadi prioritas pemeriksaan struktur. Gempa terbaru dari API BMKG di panel kanan juga bisa langsung disimulasikan dengan satu klik.

## Penutup (5:30 – 6:00)

**5:30 – 5:45**
Jadi, data statis berupa DTM, DSM, dan model bangunan, digabung dengan data dinamis dari empat API, yaitu cuaca, kualitas udara, prakiraan BMKG, dan gempa BMKG, serta analisis genangan, gempa, dan bayangan, membentuk Digital Twin yang membantu memantau kawasan dan mendukung pengambilan keputusan.

**5:45 – 6:00**
Sekian demonstrasi dari kami. Terima kasih. Wassalamualaikum.

---

### Catatan untuk yang merekam
- Rumus gempa adalah perkiraan kasar untuk perencanaan (persamaan empiris yang dikalibrasi ke perkiraan BMKG), tanpa data jenis tanah dan struktur gedung. Sebut ini sebagai keterbatasan di laporan.
- Bagian **API** memakai data langsung dari internet. Kalau salah satu API gagal, panelnya menulis "gagal dimuat". Cukup jelaskan "API sedang tidak merespons, sistem mencoba lagi otomatis".
- Kalau ada bagian yang tersendat, potong saja di editor. Waktu mulai tiap langkah tetap, jadi potongan tidak menggeser narasi bagian lain.
- Suara bisa direkam langsung, atau direkam terpisah lalu digabung di editor (CapCut, Clipchamp).
- Setelah diunggah (YouTube unlisted atau Drive), masukkan link video ke laporan.
