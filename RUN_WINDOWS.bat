@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python Launcher tidak ditemukan. Install Python 3.12 atau lebih baru.
  pause
  exit /b 1
)
py -3.12 -m venv .venv
if errorlevel 1 goto error
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 goto error
echo.
echo Ecology Lab berjalan di http://127.0.0.1:8000
echo Tekan Ctrl+C untuk menghentikan server.
python -m uvicorn main:app --host 127.0.0.1 --port 8000
 goto end
:error
echo.
echo Terjadi kesalahan saat menyiapkan atau menjalankan aplikasi.
pause
:end
endlocal
