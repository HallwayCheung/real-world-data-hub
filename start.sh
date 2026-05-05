#!/bin/bash

echo "🚀 启动 Real-world Data Hub..."
echo ""

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装 Python3"
    exit 1
fi

# 检查Node.js环境
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 未安装，请先安装 Node.js"
    exit 1
fi

# 创建数据目录
mkdir -p "$SCRIPT_DIR/backend/data"

# 安装后端依赖
echo "📦 安装后端依赖..."
cd "$SCRIPT_DIR/backend"
pip3 install -r requirements.txt -q

# 启动后端
echo "🔧 启动后端服务..."
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# 等待后端启动
sleep 3

# 安装前端依赖
echo "📦 安装前端依赖..."
cd "$SCRIPT_DIR/frontend"
npm install --silent

# 启动前端
echo "🎨 启动前端服务..."
npm start &
FRONTEND_PID=$!

cd "$SCRIPT_DIR"

echo ""
echo "✅ 系统启动完成！"
echo ""
echo "📊 后端API: http://localhost:8000"
echo "📖 API文档: http://localhost:8000/docs"
echo "🌐 前端界面: http://localhost:3000"
echo ""
echo "按 Ctrl+C 停止所有服务"

# 捕获退出信号
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM

# 等待
wait
