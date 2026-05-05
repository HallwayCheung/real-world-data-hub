from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse
import io
import csv
import json

from app.services.data_generator import DataGenerator

router = APIRouter(prefix="/export", tags=["export"])

generator = DataGenerator()


@router.get("/weather/csv")
async def export_weather_csv(days: int = Query(default=30, ge=1, le=365)):
    """导出天气数据CSV"""
    weather_df = generator.generate_weather_data(days=days)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["timestamp", "temperature", "humidity", "rainfall", "wind_speed", "condition"])

    for _, row in weather_df.iterrows():
        writer.writerow([
            row["timestamp"].isoformat(),
            row["temperature"],
            row["humidity"],
            row["rainfall"],
            row["wind_speed"],
            row["weather_condition"],
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=weather_data.csv"},
    )


@router.get("/traffic/csv")
async def export_traffic_csv(days: int = Query(default=30, ge=1, le=365)):
    """导出交通数据CSV"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["timestamp", "vehicle_count", "average_speed", "congestion_level"])

    for _, row in traffic_df.iterrows():
        writer.writerow([
            row["timestamp"].isoformat(),
            row["vehicle_count"],
            row["average_speed"],
            row["congestion_level"],
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=traffic_data.csv"},
    )


@router.get("/all/json")
async def export_all_json(days: int = Query(default=30, ge=1, le=365)):
    """导出所有数据JSON"""
    weather_df = generator.generate_weather_data(days=days)
    traffic_df = generator.generate_traffic_data(weather_df)

    data = {
        "export_info": {
            "generated_at": str(weather_df["timestamp"].max()),
            "period_days": days,
        },
        "weather_data": weather_df.to_dict(orient="records"),
        "traffic_data": traffic_df.to_dict(orient="records"),
    }

    output = io.StringIO()
    json.dump(data, output, default=str, ensure_ascii=False, indent=2)
    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="application/json",
        headers={"Content-Disposition": "attachment; filename=data_export.json"},
    )
