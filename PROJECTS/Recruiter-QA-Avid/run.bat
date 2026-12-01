@echo off
echo ======================================================================
echo    Starting AVID AI - Interactive Portfolio & Recruiter Analytics
echo ======================================================================
echo.

:: Ensure python packages are installed
python -m pip install -r requirements.txt > nul 2>&1

:: Run seed if data is empty
python -c "from backend.database import queries_collection; from scripts.seed_logs import populate_sample_logs; populate_sample_logs(50) if queries_collection.count_documents({}) == 0 else None"

echo [1/2] Launching AVID AI Backend Server (FastAPI + React SPA) on http://127.0.0.1:8000
start "" http://127.0.0.1:8000
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000 --reload
pause
