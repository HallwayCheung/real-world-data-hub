import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import math


class DataGenerator:
    """生成具有真实趋势的模拟数据"""

    def __init__(self, seed: int = None):
        # 使用当前日期作为结束日期，向前生成数据
        self.end_date = datetime.now().replace(minute=0, second=0, microsecond=0)
        # 使用时间戳作为种子，确保每次生成略有不同的数据
        if seed is None:
            seed = int(self.end_date.timestamp()) % 10000
        np.random.seed(seed)

    def generate_weather_data(
        self, days: int = 30, hours_per_day: int = 24
    ) -> pd.DataFrame:
        """生成天气数据，包含日周期和季节性趋势"""
        total_hours = days * hours_per_day
        # 从当前时间向前生成数据
        start_date = self.end_date - timedelta(hours=total_hours - 1)
        timestamps = [
            start_date + timedelta(hours=i) for i in range(total_hours)
        ]

        temperatures = []
        humidities = []
        rainfalls = []
        wind_speeds = []
        conditions = []

        for i, ts in enumerate(timestamps):
            hour = ts.hour
            day_of_year = ts.timetuple().tm_yday

            base_temp = 15 + 10 * math.sin(2 * math.pi * day_of_year / 365)
            daily_variation = 5 * math.sin(2 * math.pi * (hour - 6) / 24)
            temp = base_temp + daily_variation + np.random.normal(0, 2)
            temperatures.append(round(temp, 1))

            base_humidity = 60 + 20 * math.sin(2 * math.pi * day_of_year / 365 + math.pi)
            humidity = base_humidity + np.random.normal(0, 10)
            humidity = max(20, min(100, humidity))
            humidities.append(round(humidity, 1))

            rain_prob = 0.3 if humidity > 70 else 0.1
            rainfall = (
                np.random.exponential(5) if np.random.random() < rain_prob else 0
            )
            rainfalls.append(round(rainfall, 1))

            base_wind = 10 + 5 * math.sin(2 * math.pi * day_of_year / 365)
            wind = base_wind + np.random.normal(0, 3)
            wind_speeds.append(round(max(0, wind), 1))

            if rainfall > 5:
                condition = "rainy"
            elif rainfall > 0:
                condition = "drizzle"
            elif temp > 25:
                condition = "sunny"
            elif temp < 5:
                condition = "cold"
            else:
                condition = "cloudy"
            conditions.append(condition)

        return pd.DataFrame(
            {
                "timestamp": timestamps,
                "temperature": temperatures,
                "humidity": humidities,
                "rainfall": rainfalls,
                "wind_speed": wind_speeds,
                "weather_condition": conditions,
            }
        )

    def generate_traffic_data(
        self, weather_df: pd.DataFrame
    ) -> pd.DataFrame:
        """基于天气数据生成交通数据，体现天气对交通的影响"""
        timestamps = weather_df["timestamp"].tolist()
        vehicle_counts = []
        average_speeds = []
        congestion_levels = []

        for i, ts in enumerate(timestamps):
            hour = ts.hour
            is_weekday = ts.weekday() < 5
            weather_row = weather_df.iloc[i]

            if is_weekday:
                if 7 <= hour <= 9:
                    base_traffic = 800 + np.random.normal(0, 100)
                elif 17 <= hour <= 19:
                    base_traffic = 900 + np.random.normal(0, 100)
                elif 11 <= hour <= 14:
                    base_traffic = 500 + np.random.normal(0, 80)
                else:
                    base_traffic = 200 + np.random.normal(0, 50)
            else:
                if 10 <= hour <= 18:
                    base_traffic = 400 + np.random.normal(0, 80)
                else:
                    base_traffic = 150 + np.random.normal(0, 40)

            rain_effect = 1 - (weather_row["rainfall"] / 50)
            rain_effect = max(0.5, min(1, rain_effect))
            base_traffic *= rain_effect

            if weather_row["temperature"] < 0 or weather_row["temperature"] > 35:
                base_traffic *= 0.85

            vehicle_count = max(50, int(base_traffic))
            vehicle_counts.append(vehicle_count)

            base_speed = 60
            if is_weekday and (7 <= hour <= 9 or 17 <= hour <= 19):
                base_speed = 35
            speed_reduction = (vehicle_count / 1000) * 15
            rain_reduction = weather_row["rainfall"] * 0.5
            avg_speed = max(15, base_speed - speed_reduction - rain_reduction + np.random.normal(0, 5))
            average_speeds.append(round(avg_speed, 1))

            congestion = min(1.0, vehicle_count / 1000 + weather_row["rainfall"] / 100)
            congestion_levels.append(round(congestion, 2))

        return pd.DataFrame(
            {
                "timestamp": timestamps,
                "vehicle_count": vehicle_counts,
                "average_speed": average_speeds,
                "congestion_level": congestion_levels,
                "road_segment": "main_road",
            }
        )

    def generate_dataset(self, days: int = 30) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """生成完整的天气和交通数据集"""
        weather_df = self.generate_weather_data(days)
        traffic_df = self.generate_traffic_data(weather_df)
        return weather_df, traffic_df
