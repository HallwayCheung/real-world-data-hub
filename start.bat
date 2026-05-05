@echo off
chcp 65001 >nul

echo 🚀 启动 Real-world Data Hub...
echo.

REM 创建数据目录
if not exist "backend\data" mkdir "backend\data"

REM 启动后端
echo 📦 安装后端依赖...
cd backend
pip install -r requirements.txt -q

echo 🔧 启动后端服务...
start "Backend" python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
cd ..

REM 等待后端启动
timeout /t 3 /nobreak >nul

REM 启动前端
echo 📦 安装前端依赖...
cd frontend
call npm install --silent

echo 🎨 启动前端服务...
start "Frontend" npm start
cd ..

echo.
echo ✅ 系统启动完成！
echo.
echo 📊 后端API: http://localhost:8000
echo 📖 API文档: http://localhost:8000/docs
echo 🌐 前端界面: http://localhost:3000
echo.
echo 按任意键停止所有服务...
pause >nul

taskkill /FI "WindowTitle eq Backend*" /F >nul 2>&1
taskkill /FI "WindowTitle eq Frontend*" /F >nul 2>&1
