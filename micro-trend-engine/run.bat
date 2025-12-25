@echo off
echo Starting Micro-Trend Detection Engine...

REM Start Docker services (Kafka, Elasticsearch, MongoDB, Spark)
echo Starting Docker services...
docker-compose -f docker/docker-compose.yml up -d

REM Wait for services to be ready
echo Waiting for services to initialize...
timeout /t 30 /nobreak

REM Create Kafka topics
echo Creating Kafka topics...
cd kafka
python create_topics.py
cd ..

REM Start data ingestion producers
echo Starting data producers...
start "Twitter Producer" cmd /k "cd ingestion && python twitter_producer.py"
start "Reddit Producer" cmd /k "cd ingestion && python reddit_producer.py"

REM Start Spark streaming processor
echo Starting Spark processor...
start "Spark Processor" cmd /k "cd spark && python pyspark_streaming.py"

REM Start backend API
echo Starting backend API...
start "Backend API" cmd /k "cd backend && python main.py"

REM Start frontend dashboard
echo Starting frontend dashboard...
start "Frontend Dashboard" cmd /k "cd frontend && npm start"

echo.
echo Micro-Trend Detection Engine is starting up...
echo.
echo Services will be available at:
echo - Frontend Dashboard: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - Elasticsearch: http://localhost:9200
echo - Kafka: localhost:9092
echo - MongoDB: localhost:27017
echo.
echo Press any key to stop all services...
pause >nul

REM Stop all services
echo Stopping all services...
docker-compose -f docker/docker-compose.yml down
taskkill /f /im python.exe >nul 2>&1
taskkill /f /im node.exe >nul 2>&1
echo All services stopped.