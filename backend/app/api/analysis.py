from fastapi import APIRouter, Query
from typing import Optional

from app.services.data_generator import DataGenerator
from app.services.analysis_engine import AnalysisEngine
from app.services.insight_generator import InsightGenerator
from app.services.cache_service import cache

router = APIRouter(prefix="/analysis", tags=["analysis"])

generator = DataGenerator()
analysis_engine = AnalysisEngine()
insight_generator = InsightGenerator()


@router.get("/correlation")
async def get_correlation_analysis(
    days: int = Query(default=30, ge=7, le=90, description="分析天数"),
):
    """获取相关性分析结果"""
    cache_key = f"correlation:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    results = analysis_engine.perform_full_analysis(weather_df, traffic_df)

    data = {
        "status": "success",
        "analysis_period": results["time_range"],
        "data_points": results["data_points"],
        "correlations": results["correlations"],
        "correlation_matrix": results["correlation_matrix"],
        "lag_analysis": results["lag_analysis"],
        "interpretation": _generate_correlation_summary(results),
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/insight")
async def get_ai_insight(
    days: int = Query(default=30, ge=7, le=90, description="分析天数"),
):
    """获取AI生成的数据洞察"""
    cache_key = f"insight:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    analysis_results = analysis_engine.perform_full_analysis(weather_df, traffic_df)
    insights = insight_generator.generate_weather_traffic_insight(analysis_results)

    data = {
        "status": "success",
        "insights": [
            {
                "category": insight.category,
                "title": insight.title,
                "content": insight.content,
                "confidence": insight.confidence,
                "supporting_data": insight.supporting_data,
            }
            for insight in insights
        ],
        "generated_at": str(weather_df["timestamp"].max()),
        "data_period": {
            "start": str(weather_df["timestamp"].min()),
            "end": str(weather_df["timestamp"].max()),
            "days": days,
        },
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/matrix")
async def get_correlation_matrix(
    days: int = Query(default=30, ge=7, le=90),
):
    """获取相关性矩阵（用于热力图）"""
    cache_key = f"matrix:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    results = analysis_engine.perform_full_analysis(weather_df, traffic_df)
    matrix_data = results["correlation_matrix"]

    data = {
        "status": "success",
        "matrix": matrix_data["values"],
        "x_labels": matrix_data["traffic_vars"],
        "y_labels": matrix_data["weather_vars"],
        "color_scale": {
            "min": -1,
            "max": 1,
            "midpoint": 0,
        },
    }

    cache.set(cache_key, data, ttl=600)
    return data


def _generate_correlation_summary(results: dict) -> str:
    """生成相关性分析总结"""
    correlations = results.get("correlations", {})
    significant_pairs = []

    for pair_name, pair_data in correlations.items():
        corr = pair_data.get("correlation", 0)
        p_value = pair_data.get("p_value", 1)
        if abs(corr) > 0.3 and p_value < 0.05:
            significant_pairs.append((pair_name, corr))

    if not significant_pairs:
        return "在当前数据范围内，天气因素与交通指标之间没有发现显著的相关性。这可能意味着影响交通的因素比较复杂，或者需要更多数据来揭示潜在的关联。"

    strongest = max(significant_pairs, key=lambda x: abs(x[1]))
    var1, var2 = strongest[0].split("_vs_")
    corr_val = strongest[1]

    if corr_val > 0:
        direction = "正相关"
        interpretation = f"当{var1}增加时，{var2}也可能相应增加"
    else:
        direction = "负相关"
        interpretation = f"当{var1}增加时，{var2}可能有所下降"

    return (
        f"分析发现，{var1}与{var2}之间存在最强的{direction}（r={corr_val:.3f}）。"
        f"{interpretation}。"
        f"当然，相关性不等于因果关系，这个发现只是提供了一个可能的线索。"
    )
