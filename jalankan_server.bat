@echo off
REM Menjalankan server lokal KIPP IKN Digital Twin dan langsung membukanya di Microsoft Edge
cd /d "%~dp0"

REM Cari Python: Anaconda dulu (python biasa di PATH cuma shortcut Microsoft Store)
set "PY="
if exist "%USERPROFILE%\anaconda3\python.exe" set "PY=%USERPROFILE%\anaconda3\python.exe"
if not defined PY if exist "%USERPROFILE%\miniconda3\python.exe" set "PY=%USERPROFILE%\miniconda3\python.exe"
if not defined PY if exist "%ProgramData%\anaconda3\python.exe" set "PY=%ProgramData%\anaconda3\python.exe"
if not defined PY where py >nul 2>nul && set "PY=py"
if not defined PY set "PY=python"

REM Buka Edge 3 detik lagi (setelah server siap)
start "" cmd /c "timeout /t 3 >nul & start msedge --start-maximized http://localhost:8000"

echo Memakai Python: %PY%
echo Server berjalan di http://localhost:8000
echo JANGAN tutup / klik / tekan apa pun di jendela ini selama web dipakai. Minimize saja.
"%PY%" -m http.server 8000
pause
