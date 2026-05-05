from fastapi import APIRouter, Query, HTTPException
from datetime import datetime, timedelta
from typing import Optional
import pandas as pd

from app.services.data_generator import DataGenerator
from app.services.cache_service import cache
from app.core.config import settings

router = APIRouter(prefix="/weather", tags=["weather"])

generator = DataGenerator()


@router.get("")
async def get_weather(
    days: int = Query(default=7, ge=1, le=90, description="获取天数"),
    source: str = Query(default="simulated", description="数据源: simulated 或 api"),
):
    """获取天气数据"""
    cache_key = f"weather:{days}:{source}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    if source == "api" and settings.WEATHER_API_KEY:
        try:
            data = await _fetch_real_weather(days)
        except Exception as e:
            data = _generate_simulated_weather(days)
            data["note"] = f"实时API调用失败，使用模拟数据: {str(e)}"
    else:
        data = _generate_simulated_weather(days)

    cache.set(cache_key, data, ttl=300)
    return data


@router.get("/current")
async def get_current_weather():
    """获取当前天气"""
    now = datetime.now()
    weather_df = generator.generate_weather_data(days=1)
    current = weather_df.iloc[-1]

    return {
        "timestamp": now.isoformat(),
        "temperature": current["temperature"],
        "humidity": current["humidity"],
        "rainfall": current["rainfall"],
        "wind_speed": current["wind_speed"],
        "weather_condition": current["weather_condition"],
        "source": "simulated",
    }


@router.get("/summary")
async def get_weather_summary(days: int = Query(default=7, ge=1, le=90)):
    """获取天气摘要"""
    weather_df = generator.generate_weather_data(days=days)

    return {
        "period": {
            "start": weather_df["timestamp"].min().isoformat(),
            "end": weather_df["timestamp"].max().isoformat(),
            "days": days,
        },
        "temperature": {
            "mean": round(weather_df["temperature"].mean(), 1),
            "min": round(weather_df["temperature"].min(), 1),
            "max": round(weather_df["temperature"].max(), 1),
        },
        "humidity": {
            "mean": round(weather_df["humidity"].mean(), 1),
            "min": round(weather_df["humidity"].min(), 1),
            "max": round(weather_df["humidity"].max(), 1),
        },
        "rainfall": {
            "total": round(weather_df["rainfall"].sum(), 1),
            "mean": round(weather_df["rainfall"].mean(), 1),
            "rainy_hours": int((weather_df["rainfall"] > 0).sum()),
        },
        "dominant_condition": weather_df["weather_condition"].mode().iloc[0],
    }


def _generate_simulated_weather(days: int) -> dict:
    """生成模拟天气数据"""
    weather_df = generator.generate_weather_data(days=days)

    return {
        "source": "simulated",
        "period": {
            "start": weather_df["timestamp"].min().isoformat(),
            "end": weather_df["timestamp"].max().isoformat(),
            "days": days,
        },
        "data": weather_df.to_dict(orient="records"),
        "summary": {
            "avg_temperature": round(weather_df["temperature"].mean(), 1),
            "total_rainfall": round(weather_df["rainfall"].sum(), 1),
            "avg_humidity": round(weather_df["humidity"].mean(), 1),
        },
    }


async def _fetch_real_weather(days: int) -> dict:
    """从真实API获取天气数据"""
    import httpx

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{settings.WEATHER_API_URL}/forecast",
            params={
                "q": "Beijing",
                "appid": settings.WEATHER_API_KEY,
                "units": "metric",
                "cnt": min(days * 8, 40),
            },
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code, detail="Weather API error"
            )

        data = response.json()
        records = []
        for item in data.get("list", []):
            records.append(
                {
                    "timestamp": item["dt_txt"],
                    "temperature": item["main"]["temp"],
                    "humidity": item["main"]["humidity"],
                    "rainfall": item.get("rain", {}).get("3h", 0),
                    "wind_speed": item["wind"]["speed"],
                    "weather_condition": item["weather"][0]["main"].lower(),
                }
            )

        return {
            "source": "api",
            "city": data.get("city", {}).get("name", "Unknown"),
            "data": records,
        }
