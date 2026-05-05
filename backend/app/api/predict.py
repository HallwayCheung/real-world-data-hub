from fastapi import APIRouter, Query, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

from app.services.data_generator import DataGenerator
from app.services.prediction_service import PredictionService
from app.services.insight_generator import InsightGenerator
from app.services.cache_service import cache

router = APIRouter(prefix="/predict", tags=["prediction"])

generator = DataGenerator()
prediction_service = PredictionService()
insight_generator = InsightGenerator()


class PredictionRequest(BaseModel):
    temperature: Optional[float] = 20
    humidity: Optional[float] = 60
    rainfall: Optional[float] = 0
    wind_speed: Optional[float] = 10
    hour: Optional[int] = None
    day_of_week: Optional[int] = None


@router.post("/traffic")
async def predict_traffic(request: PredictionRequest):
    """预测交通流量"""
    if prediction_service.model is None:
        weather_df = generator.generate_weather_data(days=30)
        traffic_df = generator.generate_traffic_data(weather_df)
        prediction_service.train_model(weather_df, traffic_df)

    weather_conditions = {
        "temperature": request.temperature,
        "humidity": request.humidity,
        "rainfall": request.rainfall,
        "wind_speed": request.wind_speed,
    }

    now = datetime.now()
    time_context = {
        "hour": request.hour if request.hour is not None else now.hour,
        "day_of_week": request.day_of_week if request.day_of_week is not None else now.weekday(),
    }

    result = prediction_service.predict(weather_conditions, time_context)

    insight_text = insight_generator.generate_prediction_insight(
        result.predicted_value,
        f"当前时段的车流量"
    )

    return {
        "status": "success",
        "prediction": {
            "vehicle_count": int(result.predicted_value),
            "confidence_interval": {
                "lower": int(result.confidence_lower),
                "upper": int(result.confidence_upper),
            },
        },
        "input_conditions": {
            "weather": weather_conditions,
            "time": time_context,
        },
        "feature_importance": result.feature_importance,
        "insight": insight_text,
        "disclaimer": "预测基于历史数据模式，仅供参考，不构成任何决策建议。",
    }


@router.get("/traffic/quick")
async def quick_predict_traffic(
    temperature: float = Query(default=20, description="温度"),
    rainfall: float = Query(default=0, description="降雨量"),
):
    """快速预测交通流量"""
    if prediction_service.model is None:
        weather_df = generator.generate_weather_data(days=30)
        traffic_df = generator.generate_traffic_data(weather_df)
        prediction_service.train_model(weather_df, traffic_df)

    weather_conditions = {
        "temperature": temperature,
        "humidity": 60,
        "rainfall": rainfall,
        "wind_speed": 10,
    }

    now = datetime.now()
    time_context = {"hour": now.hour, "day_of_week": now.weekday()}

    result = prediction_service.predict(weather_conditions, time_context)

    return {
        "predicted_vehicles": int(result.predicted_value),
        "confidence_range": f"{int(result.confidence_lower)} - {int(result.confidence_upper)}",
    }


@router.get("/model/info")
async def get_model_info():
    """获取模型信息"""
    if prediction_service.model is None:
        return {"status": "untrained", "message": "模型尚未训练"}

    return {
        "status": "trained",
        "model_type": "Polynomial Regression",
        "feature_names": prediction_service.feature_names,
    }


@router.post("/model/train")
async def train_model(days: int = Query(default=30, ge=7, le=90)):
    """训练预测模型"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    training_info = prediction_service.train_model(weather_df, traffic_df)

    return {
        "status": "success",
        "training_info": training_info,
        "message": "模型训练完成",
    }
