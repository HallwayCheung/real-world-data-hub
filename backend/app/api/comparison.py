from fastapi import APIRouter, Query
from typing import Optional

from app.services.multi_source_generator import MultiSourceGenerator
from app.services.comparison_service import ComparisonService
from app.services.cache_service import cache

router = APIRouter(prefix="/comparison", tags=["comparison"])

generator = MultiSourceGenerator()
comparison_service = ComparisonService()


@router.get("/weekday-weekend")
async def compare_weekday_weekend(
    source: str = Query(default="traffic", description="数据源"),
    days: int = Query(default=14, ge=7, le=60),
):
    """对比工作日和周末数据"""
    cache_key = f"comparison:ww:{source}:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)

    if source not in all_data:
        return {"status": "error", "message": f"数据源 '{source}' 不存在"}

    result = comparison_service.compare_weekday_weekend(all_data[source])

    data = {
        "status": "success",
        "source": source,
        "comparison": result,
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/hourly-pattern")
async def get_hourly_pattern(
    source: str = Query(default="traffic", description="数据源"),
    metric: str = Query(default="vehicle_count", description="指标"),
    days: int = Query(default=14, ge=7, le=60),
):
    """获取每小时数据模式"""
    cache_key = f"comparison:hourly:{source}:{metric}:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)

    if source not in all_data:
        return {"status": "error", "message": f"数据源 '{source}' 不存在"}

    result = comparison_service.compare_hourly_patterns(all_data[source], metric)

    data = {
        "status": "success",
        "source": source,
        "pattern": result,
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/time-periods")
async def compare_time_periods(
    source: str = Query(default="traffic", description="数据源"),
    days: int = Query(default=14, ge=7, le=60),
):
    """对比不同时间段数据"""
    all_data = generator.generate_all_sources(days)

    if source not in all_data:
        return {"status": "error", "message": f"数据源 '{source}' 不存在"}

    df = all_data[source]
    timestamps = df["timestamp"]

    mid_point = len(timestamps) // 2
    period1_start = str(timestamps.iloc[0])
    period1_end = str(timestamps.iloc[mid_point])
    period2_start = str(timestamps.iloc[mid_point + 1])
    period2_end = str(timestamps.iloc[-1])

    result = comparison_service.compare_time_periods(
        df, period1_start, period1_end, period2_start, period2_end
    )

    return {
        "status": "success",
        "source": source,
        "comparison": result,
    }
