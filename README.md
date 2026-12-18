# Digital Twin KIPP IKN

Aplikasi web visualisasi *Digital Twin* Kawasan Inti Pusat Pemerintahan (KIPP), Ibu Kota Nusantara (IKN) berbasis peta/globe 3D untuk menampilkan data permukaan, analisis raster, model 3D bangunan, serta informasi lingkungan.

## Prasyarat

* **Python 3** terpasang dan terdaftar di *PATH* sistem (dibutuhkan oleh skrip `.bat` untuk menjalankan server lokal).
* **Browser modern** (Google Chrome, Microsoft Edge, atau Firefox) dengan dukungan WebGL aktif.
* File `jalankan_server.bat`, `index.html`, serta seluruh aset web (`.geojson`, `.json`, `.glb`, dan folder *tile*/aset) berada di folder yang sama.

## Cara Menjalankan Program (.bat)

1. **Jalankan file `.bat`:**
   Buka folder proyek di File Explorer, lalu klik ganda **`jalankan_server.bat`** (atau jalankan lewat CMD dengan mengetik `jalankan_server.bat` lalu tekan **Enter**).
2. **Buka di browser:**
   Akses alamat lokal yang dibuka/ditampilkan oleh skrip server (umumnya `http://localhost:8000`).
3. **Muat ulang jika tampilan belum berubah:**
   Tekan **`Ctrl + F5`** (atau buka di jendela *Incognito* / *InPrivate*) untuk melewati *cache* browser.

## Catatan

* Biarkan jendela terminal/CMD dari `jalankan_server.bat` tetap terbuka selama aplikasi sedang digunakan; tutup jendela tersebut untuk menghentikan server.
* Pesan `404 File not found` pada *tile* di luar area cakupan atau level *zoom* tertentu saat kamera berada jauh adalah hal yang wajar apabila *tile* hanya disediakan untuk area atau level *zoom* tertentu.

## Cara Membuat untuk Case yang Berbeda

Seluruh skrip Python di bawah ini dijalankan melalui **OSGeo4W Shell**:

1. **`proses_ikn.py`:** Membagi *point cloud* ke dalam *tiles*, melakukan *filtering noise* dan klasifikasi *ground*, membuat DEM (*DTM*, *DSM*, *Slope*, *Hillshade*), serta menghasilkan kontur dengan interval 1 meter. Konfigurasi pemrosesan *point cloud* dibaca dari `pipeline.json` dan `pipeline_pc.json`.
2. Masukkan DTM dan DSM ke dalam *software* GIS yang dapat memproses raster, lalu buat nDSM dengan operasi pengurangan DSM − DTM.
3. Cari *footprint* bangunan dengan digitasi manual dari *orthophoto*, atau gunakan data dari OSM.
4. Ekstraksi tinggi bangunan dari nDSM, lalu simpan sebagai atribut tinggi.
5. **`buat_tile_raster.py`:** Membagi layer raster menjadi *tiles* agar lebih ringan saat dimasukkan ke web.
6. **`gabung_pointcloud.py`:** Menyatukan kembali *point cloud* jika dibutuhkan, termasuk menghasilkan data yang berasal dari *ground*.
7. **`buat_terrain.py`:** Membuat *terrain* 3D berdasarkan DTM yang telah dihasilkan, lalu mengubahnya menjadi *tiles* agar lebih ringan saat di-*load* ke web.

