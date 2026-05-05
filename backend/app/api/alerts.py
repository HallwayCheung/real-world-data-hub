from fastapi import APIRouter, Query
from typing import Optional, Dict

from app.services.multi_source_generator import MultiSourceGenerator
from app.services.alert_service import AlertService
from app.services.cache_service import cache

router = APIRouter(prefix="/alerts", tags=["alerts"])

generator = MultiSourceGenerator()
alert_service = AlertService()


@router.get("")
async def get_alerts(days: int = Query(default=3, ge=1, le=30)):
    """获取所有告警"""
    cache_key = f"alerts:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)
    alerts = alert_service.check_alerts(all_data)
    summary = alert_service.get_alert_summary(alerts)

    data = {
        "status": "success",
        "alerts": [
            {
                "id": a.id,
                "timestamp": a.timestamp,
                "level": a.level,
                "category": a.category,
                "title": a.title,
                "message": a.message,
                "value": a.value,
                "threshold": a.threshold,
                "source": a.source,
            }
            for a in alerts
        ],
        "summary": summary,
    }

    cache.set(cache_key, data, ttl=120)
    return data


@router.get("/summary")
async def get_alert_summary(days: int = Query(default=3, ge=1, le=30)):
    """获取告警摘要"""
    all_data = generator.generate_all_sources(days)
    alerts = alert_service.check_alerts(all_data)
    summary = alert_service.get_alert_summary(alerts)

    return {
        "status": "success",
        "summary": summary,
    }


@router.get("/thresholds")
async def get_thresholds():
    """获取当前告警阈值"""
    return {
        "status": "success",
        "thresholds": alert_service.default_thresholds,
    }
