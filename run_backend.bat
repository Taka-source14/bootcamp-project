@echo off
setlocal
cd /d "%~dp0"

set PYTHONPATH=%CD%

echo [SmartSched] Bagimliliklar kuruluyor...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Python bulunamadi. Lutfen Python 3.11+ kurun ve PATH'e ekleyin.
    exit /b 1
)

echo [SmartSched] ML artifacts kontrol ediliyor...
python backend\scripts\build_artifacts.py
if errorlevel 1 exit /b 1

echo [SmartSched] Backend baslatiliyor: http://127.0.0.1:8000
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
