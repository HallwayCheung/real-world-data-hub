from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse
import io
import csv
import json

from app.services.data_generator import DataGenerator
from app.services.anomaly_detector import AnomalyDetector
from app.services.cache_service import cache

router = APIRouter(prefix="/anomaly", tags=["anomaly"])

generator = DataGenerator()
detector = AnomalyDetector()


@router.get("")
async def detect_anomalies(days: int = Query(default=30, ge=7, le=90)):
    """检测数据异常"""
    cache_key = f"anomaly:{days}"
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data

    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    weather_anomalies = detector.detect_anomalies(
        weather_df, ["temperature", "humidity", "rainfall", "wind_speed"]
    )
    traffic_anomalies = detector.detect_anomalies(
        traffic_df, ["vehicle_count", "average_speed", "congestion_level"]
    )

    all_anomalies = weather_anomalies + traffic_anomalies
    summary = detector.get_anomaly_summary(all_anomalies)

    data = {
        "status": "success",
        "anomalies": [
            {
                "timestamp": a.timestamp,
                "variable": a.variable,
                "value": a.value,
                "expected_range": a.expected_range,
                "severity": a.severity,
                "description": a.description,
            }
            for a in all_anomalies[:50]
        ],
        "summary": summary,
        "analysis_period": {
            "start": str(weather_df["timestamp"].min()),
            "end": str(weather_df["timestamp"].max()),
            "days": days,
        },
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.get("/summary")
async def get_anomaly_summary(days: int = Query(default=30, ge=7, le=90)):
    """获取异常摘要"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    weather_anomalies = detector.detect_anomalies(
        weather_df, ["temperature", "humidity", "rainfall", "wind_speed"]
    )
    traffic_anomalies = detector.detect_anomalies(
        traffic_df, ["vehicle_count", "average_speed", "congestion_level"]
    )

    all_anomalies = weather_anomalies + traffic_anomalies
    summary = detector.get_anomaly_summary(all_anomalies)

    return {
        "status": "success",
        "summary": summary,
        "weather_anomaly_count": len(weather_anomalies),
        "traffic_anomaly_count": len(traffic_anomalies),
    }
