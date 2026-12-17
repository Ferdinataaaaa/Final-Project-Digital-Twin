@echo off
REM Membuka Digital Twin di Edge layar penuh dan Mode Video mulai sendiri (hitung mundur 15 detik).
REM Server harus sudah jalan (jalankan_server.bat).
start "" msedge --new-window --start-fullscreen "http://localhost:8000/?video=1"
