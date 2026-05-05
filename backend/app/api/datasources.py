from fastapi import APIRouter, Query
from typing import Optional, List

from app.services.multi_source_generator import MultiSourceGenerator
from app.services.cache_service import cache

router = APIRouter(prefix="/datasources", tags=["datasources"])

generator = MultiSourceGenerator()


@router.get("")
async def list_datasources():
    """列出所有可用数据源"""
    sources = [
        {"id": "weather", "name": "天气数据", "icon": "🌤️", "description": "温度、湿度、降雨、风速、气压、UV指数"},
        {"id": "traffic", "name": "交通数据", "icon": "🚗", "description": "车流量、平均速度、拥堵指数、事故数"},
        {"id": "air_quality", "name": "空气质量", "icon": "🌿", "description": "AQI、PM2.5、PM10、CO、NO2"},
        {"id": "energy", "name": "能源消耗", "icon": "⚡", "description": "电力、燃气、用水、可再生能源、碳排放"},
        {"id": "transit", "name": "公共交通", "icon": "🚇", "description": "公交客流、地铁客流、出租车、共享单车"},
        {"id": "parking", "name": "停车数据", "icon": "🅿️", "description": "总车位、占用数、空闲数、占用率"},
        {"id": "events", "name": "活动事件", "icon": "🎪", "description": "体育赛事、演唱会、节日、参与人数"},
        {"id": "social_media", "name": "社交媒体", "icon": "📱", "description": "发帖量、情感指数、热门话题、互动率"},
        {"id": "economy", "name": "经济指标", "icon": "📈", "description": "股指、汇率、消费指数、零售额"},
        {"id": "emergency", "name": "应急服务", "icon": "🚨", "description": "火灾、医疗、警务、响应时间"},
        {"id": "tourism", "name": "旅游数据", "icon": "✈️", "description": "游客量、酒店入住率、消费额"},
    ]
    return {"status": "success", "sources": sources, "total": len(sources)}


@router.get("/summary")
async def get_all_summary(days: int = Query(default=7, ge=1, le=30)):
    """获取所有数据源摘要"""
    cache_key = f"datasources_summary:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)
    summaries = {}

    name_map = {
        "weather": "天气数据",
        "traffic": "交通数据",
        "air_quality": "空气质量",
        "energy": "能源消耗",
        "transit": "公共交通",
        "parking": "停车数据",
        "events": "活动事件",
        "social_media": "社交媒体",
        "economy": "经济指标",
        "emergency": "应急服务",
        "tourism": "旅游数据",
    }

    for key, df in all_data.items():
        summaries[key] = generator.get_source_summary(name_map.get(key, key), df)

    data = {
        "status": "success",
        "sources": summaries,
        "total_sources": len(summaries),
        "data_period": days,
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/{source_id}")
async def get_source_data(
    source_id: str,
    days: int = Query(default=7, ge=1, le=30),
):
    """获取特定数据源数据"""
    cache_key = f"datasource:{source_id}:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)

    if source_id not in all_data:
        return {"status": "error", "message": f"数据源 '{source_id}' 不存在"}

    df = all_data[source_id]

    data = {
        "status": "success",
        "source": source_id,
        "records": len(df),
        "data": df.to_dict(orient="records"),
        "summary": generator.get_source_summary(source_id, df),
    }

    cache.set(cache_key, data, ttl=300)
    return data


@router.get("/compare/{source1}/{source2}")
async def compare_sources(
    source1: str,
    source2: str,
    days: int = Query(default=7, ge=1, le=30),
):
    """对比两个数据源"""
    all_data = generator.generate_all_sources(days)

    if source1 not in all_data or source2 not in all_data:
        return {"status": "error", "message": "数据源不存在"}

    df1 = all_data[source1]
    df2 = all_data[source2]

    from app.services.analysis_engine import AnalysisEngine
    engine = AnalysisEngine()

    aligned1, aligned2 = engine.align_time_series(df1, df2)

    correlations = {}
    num_cols1 = aligned1.select_dtypes(include=['number']).columns[:3]
    num_cols2 = aligned2.select_dtypes(include=['number']).columns[:3]

    for col1 in num_cols1:
        for col2 in num_cols2:
            result = engine.calculate_pearson_correlation(
                aligned1[col1], aligned2[col2], col1, col2
            )
            correlations[f"{col1}_vs_{col2}"] = {
                "correlation": result.correlation,
                "strength": result.strength,
                "interpretation": result.interpretation,
            }

    return {
        "status": "success",
        "source1": source1,
        "source2": source2,
        "correlations": correlations,
        "data_points": len(aligned1),
    }
