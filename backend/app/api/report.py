from fastapi import APIRouter, Query
from fastapi.responses import PlainTextResponse

from app.services.data_generator import DataGenerator
from app.services.report_generator import ReportGenerator
from app.services.cache_service import cache

router = APIRouter(prefix="/report", tags=["report"])

generator = DataGenerator()
report_gen = ReportGenerator()


@router.get("")
async def get_report(days: int = Query(default=7, ge=1, le=90)):
    """获取数据分析报告"""
    cache_key = f"report:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    report = report_gen.generate_daily_report(weather_df, traffic_df)

    cache.set(cache_key, report, ttl=600)
    return report


@router.get("/text", response_class=PlainTextResponse)
async def get_report_text(days: int = Query(default=7, ge=1, le=90)):
    """获取纯文本格式报告"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    report = report_gen.generate_daily_report(weather_df, traffic_df)
    return report_gen.format_report_text(report)
