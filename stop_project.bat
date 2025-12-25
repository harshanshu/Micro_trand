@echo off
echo Stopping Micro-Trend Engine...

echo Stopping Docker services...
cd /d D:\Micro_trand\micro-trend-engine\docker
docker-compose down

echo Stopping Python processes...
taskkill /IM python.exe /F

echo Stopping Node processes...
taskkill /IM node.exe /F

echo All services stopped.
pause