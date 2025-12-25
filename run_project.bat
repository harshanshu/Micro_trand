@echo off
echo Starting Micro-Trend Engine...

echo Starting Docker services...
cd /d D:\Micro_trand\micro-trend-engine\docker
docker-compose up -d

timeout /t 10 /nobreak > nul

echo Starting backend...
start cmd /k "cd /d D:\Micro_trand\micro-trend-engine\backend && D:\Micro_trand\.venv\Scripts\activate && python -m uvicorn main:app --host 0.0.0.0 --port 8000"

timeout /t 5 /nobreak > nul

echo Starting frontend...
start cmd /k "cd /d D:\Micro_trand\micro-trend-engine\frontend && npm start"

echo All services started. Access the dashboard at http://localhost:3001
pause