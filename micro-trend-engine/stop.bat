@echo off
echo Stopping Micro-Trend Detection Engine...

REM Stop Docker services
echo Stopping Docker services...
docker-compose -f docker/docker-compose.yml down

REM Kill all related processes
echo Killing background processes...
taskkill /f /im python.exe >nul 2>&1
taskkill /f /im node.exe >nul 2>&1
taskkill /f /im java.exe >nul 2>&1

REM Clean up any remaining processes
for /f "tokens=2" %%i in ('tasklist ^| findstr "python\|node\|java"') do (
    taskkill /f /pid %%i >nul 2>&1
)

echo All services stopped successfully.