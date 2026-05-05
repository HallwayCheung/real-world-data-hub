from fastapi import APIRouter, Query
from datetime import datetime
import pandas as pd

from app.services.data_generator import DataGenerator
from app.services.cache_service import cache

router = APIRouter(prefix="/traffic", tags=["traffic"])

generator = DataGenerator()


@router.get("")
async def get_traffic(
    days: int = Query(default=7, ge=1, le=90, description="获取天数"),
):
    """获取交通数据"""
    cache_key = f"traffic:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    data = {
        "source": "simulated",
        "period": {
            "start": traffic_df["timestamp"].min().isoformat(),
            "end": traffic_df["timestamp"].max().isoformat(),
            "days": days,
        },
        "data": traffic_df.to_dict(orient="records"),
        "summary": {
            "avg_vehicle_count": int(traffic_df["vehicle_count"].mean()),
            "max_vehicle_count": int(traffic_df["vehicle_count"].max()),
            "avg_speed": round(traffic_df["average_speed"].mean(), 1),
            "avg_congestion": round(traffic_df["congestion_level"].mean(), 2),
        },
    }

    cache.set(cache_key, data, ttl=300)
    return data


@router.get("/current")
async def get_current_traffic():
    """获取当前交通状况"""
    now = datetime.now()
    weather_df = generator.generate_weather_data(days=1)
    traffic_df = generator.generate_traffic_data(weather_df)
    current = traffic_df.iloc[-1]

    congestion_level = current["congestion_level"]
    if congestion_level < 0.3:
        status = "畅通"
    elif congestion_level < 0.6:
        status = "缓行"
    elif congestion_level < 0.8:
        status = "拥堵"
    else:
        status = "严重拥堵"

    return {
        "timestamp": now.isoformat(),
        "vehicle_count": int(current["vehicle_count"]),
        "average_speed": current["average_speed"],
        "congestion_level": current["congestion_level"],
        "congestion_status": status,
        "road_segment": "main_road",
        "source": "simulated",
    }


@router.get("/pattern")
async def get_traffic_pattern(days: int = Query(default=7, ge=1, le=30)):
    """获取交通模式分析"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    traffic_df["hour"] = traffic_df["timestamp"].dt.hour
    traffic_df["is_weekday"] = traffic_df["timestamp"].dt.dayofweek < 5

    weekday_hourly = (
        traffic_df[traffic_df["is_weekday"]]
        .groupby("hour")["vehicle_count"]
        .mean()
        .to_dict()
    )

    weekend_hourly = (
        traffic_df[~traffic_df["is_weekday"]]
        .groupby("hour")["vehicle_count"]
        .mean()
        .to_dict()
    )

    peak_hours = sorted(
        weekday_hourly.items(), key=lambda x: x[1], reverse=True
    )[:3]

    return {
        "weekday_pattern": {str(k): int(v) for k, v in weekday_hourly.items()},
        "weekend_pattern": {str(k): int(v) for k, v in weekend_hourly.items()},
        "peak_hours": [
            {"hour": h, "avg_vehicles": int(v)} for h, v in peak_hours
        ],
        "insights": _generate_pattern_insights(
            weekday_hourly, weekend_hourly, peak_hours
        ),
    }


def _generate_pattern_insights(
    weekday_pattern: dict, weekend_pattern: dict, peak_hours: list
) -> str:
    """生成交通模式洞察"""
    if peak_hours:
        peak_hour = peak_hours[0][0]
        if 7 <= peak_hour <= 9:
            peak_desc = "早高峰"
        elif 17 <= peak_hour <= 19:
            peak_desc = "晚高峰"
        else:
            peak_desc = f"{peak_hour}时"

        return (
            f"从数据来看，工作日的交通流量明显高于周末。"
            f"{peak_desc}时段的车流量最大，建议避开这些时段出行。"
            f"周末的交通分布相对均匀，上午10点到下午6点之间车流量较多。"
        )

    return "数据量有限，暂时无法识别出明显的交通模式。"
