from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db
from app.api import (
    health, weather, traffic, analysis, predict,
    anomaly, report, export, datasources, alerts,
    scenarios, comparison
)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="现实世界数据智能平台 - 11种数据源，智能分析，场景模拟，告警监控",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 基础服务
app.include_router(health.router)
app.include_router(weather.router)
app.include_router(traffic.router)

# 数据源
app.include_router(datasources.router)

# 分析服务
app.include_router(analysis.router)
app.include_router(predict.router)

# 监控服务
app.include_router(anomaly.router)
app.include_router(alerts.router)

# 场景与对比
app.include_router(scenarios.router)
app.include_router(comparison.router)

# 报告与导出
app.include_router(report.router)
app.include_router(export.router)


@app.on_event("startup")
async def startup_event():
    init_db()
    print(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} 已启动")
    print(f"📊 API文档: http://localhost:8000/docs")
    print(f"🔗 数据源: 11种")
    print(f"⚡ 功能: 分析 | 预测 | 告警 | 场景 | 对比")


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "现实世界数据智能平台",
        "features": [
            "11种数据源接入",
            "智能数据分析",
            "趋势预测",
            "异常检测",
            "告警监控",
            "场景模拟",
            "数据对比",
            "报告导出",
        ],
        "endpoints": {
            "health": "/health",
            "datasources": "/datasources",
            "weather": "/weather",
            "traffic": "/traffic",
            "analysis": "/analysis/*",
            "prediction": "/predict/*",
            "anomaly": "/anomaly",
            "alerts": "/alerts",
            "scenarios": "/scenarios",
            "comparison": "/comparison/*",
            "report": "/report",
            "export": "/export/*",
        },
        "docs": "/docs",
    }
