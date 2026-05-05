import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import math


class MultiSourceGenerator:
    """多源数据生成器 - 生成10+种数据源"""

    def __init__(self):
        self.end_date = datetime.now().replace(minute=0, second=0, microsecond=0)
        self.seed = int(self.end_date.timestamp()) % 10000
        np.random.seed(self.seed)

    def generate_all_sources(self, days: int = 7) -> Dict[str, pd.DataFrame]:
        """生成所有数据源"""
        return {
            "weather": self.generate_weather(days),
            "traffic": self.generate_traffic(days),
            "air_quality": self.generate_air_quality(days),
            "energy": self.generate_energy(days),
            "transit": self.generate_transit(days),
            "parking": self.generate_parking(days),
            "events": self.generate_events(days),
            "social_media": self.generate_social_media(days),
            "economy": self.generate_economy(days),
            "emergency": self.generate_emergency(days),
            "tourism": self.generate_tourism(days),
        }

    def _get_timestamps(self, days: int, freq_hours: int = 1) -> List[datetime]:
        """生成时间戳序列"""
        total = days * 24 // freq_hours
        start = self.end_date - timedelta(hours=total - 1)
        return [start + timedelta(hours=i * freq_hours) for i in range(total)]

    def generate_weather(self, days: int = 7) -> pd.DataFrame:
        """天气数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            day_of_year = ts.timetuple().tm_yday

            base_temp = 18 + 8 * math.sin(2 * math.pi * day_of_year / 365)
            daily_var = 5 * math.sin(2 * math.pi * (hour - 6) / 24)
            temp = base_temp + daily_var + np.random.normal(0, 1.5)

            humidity = 55 + 20 * math.sin(2 * math.pi * hour / 24 + math.pi) + np.random.normal(0, 8)
            humidity = max(25, min(95, humidity))

            rain_prob = 0.25 if humidity > 65 else 0.08
            rainfall = np.random.exponential(3) if np.random.random() < rain_prob else 0

            wind = 12 + 4 * math.sin(2 * math.pi * day_of_year / 365) + np.random.normal(0, 3)

            pressure = 1013 + 5 * math.sin(2 * math.pi * day_of_year / 365) + np.random.normal(0, 2)

            uv_index = max(0, 6 * math.sin(2 * math.pi * (hour - 6) / 24) + np.random.normal(0, 1))

            if rainfall > 5:
                condition = "rainy"
            elif rainfall > 0:
                condition = "drizzle"
            elif temp > 28:
                condition = "sunny"
            elif temp < 5:
                condition = "cold"
            else:
                condition = "cloudy"

            data.append({
                "timestamp": ts,
                "temperature": round(temp, 1),
                "humidity": round(humidity, 1),
                "rainfall": round(rainfall, 1),
                "wind_speed": round(max(0, wind), 1),
                "pressure": round(pressure, 1),
                "uv_index": round(max(0, uv_index), 1),
                "weather_condition": condition,
            })

        return pd.DataFrame(data)

    def generate_traffic(self, days: int = 7) -> pd.DataFrame:
        """交通数据"""
        weather_df = self.generate_weather(days)
        timestamps = weather_df["timestamp"].tolist()
        data = []

        for i, ts in enumerate(timestamps):
            hour = ts.hour
            is_weekday = ts.weekday() < 5
            weather = weather_df.iloc[i]

            if is_weekday:
                if 7 <= hour <= 9:
                    base = 850 + np.random.normal(0, 100)
                elif 17 <= hour <= 19:
                    base = 950 + np.random.normal(0, 120)
                elif 11 <= hour <= 14:
                    base = 550 + np.random.normal(0, 80)
                else:
                    base = 250 + np.random.normal(0, 60)
            else:
                base = 350 + np.random.normal(0, 80) if 10 <= hour <= 18 else 180 + np.random.normal(0, 40)

            rain_effect = max(0.6, 1 - weather["rainfall"] / 40)
            base *= rain_effect

            vehicle_count = max(80, int(base))
            speed = max(20, 65 - (vehicle_count / 800) * 20 - weather["rainfall"] * 0.3 + np.random.normal(0, 4))
            congestion = min(1.0, vehicle_count / 900 + weather["rainfall"] / 80)

            data.append({
                "timestamp": ts,
                "vehicle_count": vehicle_count,
                "average_speed": round(speed, 1),
                "congestion_level": round(congestion, 2),
                "incident_count": max(0, int(np.random.poisson(0.5) if congestion > 0.6 else np.random.poisson(0.1))),
            })

        return pd.DataFrame(data)

    def generate_air_quality(self, days: int = 7) -> pd.DataFrame:
        """空气质量数据"""
        weather_df = self.generate_weather(days)
        timestamps = weather_df["timestamp"].tolist()
        data = []

        base_aqi = 45
        for i, ts in enumerate(timestamps):
            hour = ts.hour
            weather = weather_df.iloc[i]

            traffic_factor = 1.2 if 7 <= hour <= 9 or 17 <= hour <= 19 else 0.9
            rain_factor = max(0.7, 1 - weather["rainfall"] / 30)
            wind_factor = max(0.6, 1 - weather["wind_speed"] / 40)

            aqi = base_aqi * traffic_factor * rain_factor * wind_factor + np.random.normal(0, 15)
            aqi = max(15, min(200, aqi))

            pm25 = aqi * 0.6 + np.random.normal(0, 5)
            pm10 = aqi * 0.8 + np.random.normal(0, 8)
            co = 0.5 + (aqi / 100) * 0.3 + np.random.normal(0, 0.1)
            no2 = 20 + (aqi / 100) * 30 + np.random.normal(0, 5)

            if aqi < 50:
                level = "优"
            elif aqi < 100:
                level = "良"
            elif aqi < 150:
                level = "轻度污染"
            else:
                level = "中度污染"

            data.append({
                "timestamp": ts,
                "aqi": round(aqi),
                "pm25": round(max(0, pm25), 1),
                "pm10": round(max(0, pm10), 1),
                "co": round(max(0, co), 2),
                "no2": round(max(0, no2), 1),
                "quality_level": level,
            })

        return pd.DataFrame(data)

    def generate_energy(self, days: int = 7) -> pd.DataFrame:
        """能源消耗数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            if is_weekday:
                if 8 <= hour <= 18:
                    base_electricity = 850 + np.random.normal(0, 100)
                elif 18 <= hour <= 22:
                    base_electricity = 700 + np.random.normal(0, 80)
                else:
                    base_electricity = 400 + np.random.normal(0, 50)
            else:
                base_electricity = 500 + np.random.normal(0, 60) if 10 <= hour <= 20 else 350 + np.random.normal(0, 40)

            gas = 200 + 100 * math.sin(2 * math.pi * (hour - 6) / 24) + np.random.normal(0, 30)
            water = 150 + 50 * math.sin(2 * math.pi * (hour - 8) / 24) + np.random.normal(0, 20)

            renewable = max(0, 200 * math.sin(2 * math.pi * (hour - 6) / 24) + np.random.normal(0, 30))

            data.append({
                "timestamp": ts,
                "electricity": round(max(200, base_electricity)),
                "gas": round(max(100, gas)),
                "water": round(max(80, water)),
                "renewable": round(renewable),
                "carbon_emission": round(max(200, base_electricity) * 0.5 + max(100, gas) * 0.3),
            })

        return pd.DataFrame(data)

    def generate_transit(self, days: int = 7) -> pd.DataFrame:
        """公共交通数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            if is_weekday:
                if 7 <= hour <= 9:
                    bus = 1200 + np.random.normal(0, 150)
                    metro = 2500 + np.random.normal(0, 300)
                elif 17 <= hour <= 19:
                    bus = 1100 + np.random.normal(0, 130)
                    metro = 2800 + np.random.normal(0, 350)
                else:
                    bus = 500 + np.random.normal(0, 80)
                    metro = 1000 + np.random.normal(0, 150)
            else:
                bus = 400 + np.random.normal(0, 60) if 9 <= hour <= 19 else 200 + np.random.normal(0, 40)
                metro = 800 + np.random.normal(0, 100) if 9 <= hour <= 19 else 400 + np.random.normal(0, 60)

            taxi = 300 + 200 * math.sin(2 * math.pi * (hour - 12) / 24) + np.random.normal(0, 50)
            bike = max(0, 150 * math.sin(2 * math.pi * (hour - 8) / 24) + np.random.normal(0, 30))

            data.append({
                "timestamp": ts,
                "bus_ridership": round(max(100, bus)),
                "metro_ridership": round(max(200, metro)),
                "taxi_orders": round(max(50, taxi)),
                "bike_shares": round(bike),
                "total_transit": round(max(100, bus) + max(200, metro) + max(50, taxi)),
            })

        return pd.DataFrame(data)

    def generate_parking(self, days: int = 7) -> pd.DataFrame:
        """停车数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            total_spaces = 5000
            if is_weekday:
                if 8 <= hour <= 18:
                    occupied = int(total_spaces * (0.75 + np.random.uniform(-0.1, 0.1)))
                elif 18 <= hour <= 22:
                    occupied = int(total_spaces * (0.55 + np.random.uniform(-0.1, 0.1)))
                else:
                    occupied = int(total_spaces * (0.25 + np.random.uniform(-0.05, 0.05)))
            else:
                occupied = int(total_spaces * (0.45 + np.random.uniform(-0.15, 0.15))) if 10 <= hour <= 20 else int(total_spaces * (0.2 + np.random.uniform(-0.05, 0.05)))

            available = total_spaces - occupied
            avg_duration = 2.5 + np.random.exponential(1.5)

            data.append({
                "timestamp": ts,
                "total_spaces": total_spaces,
                "occupied": occupied,
                "available": max(0, available),
                "occupancy_rate": round(occupied / total_spaces, 2),
                "avg_duration_hours": round(avg_duration, 1),
            })

        return pd.DataFrame(data)

    def generate_events(self, days: int = 7) -> pd.DataFrame:
        """活动事件数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            sports_prob = 0.15 if not is_weekday and 14 <= hour <= 22 else 0.05
            concert_prob = 0.08 if 19 <= hour <= 23 else 0.02
            festival_prob = 0.03

            has_sports = np.random.random() < sports_prob
            has_concert = np.random.random() < concert_prob
            has_festival = np.random.random() < festival_prob

            sports_attendance = np.random.randint(5000, 50000) if has_sports else 0
            concert_attendance = np.random.randint(2000, 20000) if has_concert else 0
            festival_attendance = np.random.randint(1000, 10000) if has_festival else 0

            impact_score = min(10, (sports_attendance + concert_attendance + festival_attendance) / 10000)

            data.append({
                "timestamp": ts,
                "sports_events": 1 if has_sports else 0,
                "concerts": 1 if has_concert else 0,
                "festivals": 1 if has_festival else 0,
                "total_attendance": sports_attendance + concert_attendance + festival_attendance,
                "impact_score": round(impact_score, 1),
            })

        return pd.DataFrame(data)

    def generate_social_media(self, days: int = 7) -> pd.DataFrame:
        """社交媒体数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            base_posts = 500 + 300 * math.sin(2 * math.pi * (hour - 12) / 24)
            posts = max(50, int(base_posts + np.random.normal(0, 80)))

            sentiment = 0.6 + 0.15 * math.sin(2 * math.pi * (hour - 14) / 24) + np.random.normal(0, 0.08)
            sentiment = max(0.3, min(0.9, sentiment))

            topics = ["交通", "天气", "美食", "娱乐", "工作"]
            trending = np.random.choice(topics, p=[0.25, 0.2, 0.2, 0.2, 0.15])

            data.append({
                "timestamp": ts,
                "post_count": posts,
                "sentiment_score": round(sentiment, 2),
                "trending_topic": trending,
                "engagement_rate": round(0.03 + np.random.uniform(0, 0.05), 3),
            })

        return pd.DataFrame(data)

    def generate_economy(self, days: int = 7) -> pd.DataFrame:
        """经济指标数据（每小时更新）"""
        timestamps = self._get_timestamps(days, freq_hours=1)
        data = []

        base_stock = 3200
        base_usd_cny = 7.15

        for i, ts in enumerate(timestamps):
            hour = ts.hour
            is_trading = ts.weekday() < 5 and 9 <= hour <= 15

            if is_trading:
                stock_change = np.random.normal(0, 15)
                base_stock += stock_change
            stock_index = base_stock + np.random.normal(0, 5)

            usd_cny = base_usd_cny + np.random.normal(0, 0.005)
            base_usd_cny = usd_cny

            consumer_index = 102 + np.random.normal(0, 0.5)
            retail_sales = 850 + 200 * math.sin(2 * math.pi * (hour - 12) / 24) + np.random.normal(0, 50)

            data.append({
                "timestamp": ts,
                "stock_index": round(stock_index, 2),
                "usd_cny": round(usd_cny, 4),
                "consumer_index": round(consumer_index, 1),
                "retail_sales": round(max(500, retail_sales)),
            })

        return pd.DataFrame(data)

    def generate_emergency(self, days: int = 7) -> pd.DataFrame:
        """应急服务数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour

            fire_prob = 0.03 + 0.02 * (1 if 0 <= hour <= 4 else 0)
            medical_prob = 0.08 + 0.04 * (1 if 18 <= hour <= 23 else 0)
            police_prob = 0.05 + 0.03 * (1 if 22 <= hour or hour <= 3 else 0)

            fires = np.random.poisson(2) if np.random.random() < fire_prob else 0
            medical = np.random.poisson(5) if np.random.random() < medical_prob else 0
            police = np.random.poisson(3) if np.random.random() < police_prob else 0

            response_time = 8 + np.random.exponential(3)

            data.append({
                "timestamp": ts,
                "fire_incidents": fires,
                "medical_calls": medical,
                "police_incidents": police,
                "total_incidents": fires + medical + police,
                "avg_response_time": round(response_time, 1),
            })

        return pd.DataFrame(data)

    def generate_tourism(self, days: int = 7) -> pd.DataFrame:
        """旅游数据"""
        timestamps = self._get_timestamps(days)
        data = []

        for ts in timestamps:
            hour = ts.hour
            is_weekday = ts.weekday() < 5

            if is_weekday:
                visitors = 2000 + np.random.normal(0, 300)
            else:
                visitors = 5000 + np.random.normal(0, 800)

            if 10 <= hour <= 16:
                visitors *= 1.5
            elif 18 <= hour <= 21:
                visitors *= 1.2
            else:
                visitors *= 0.6

            hotel_occupancy = 0.65 + 0.15 * (0 if is_weekday else 1) + np.random.uniform(-0.1, 0.1)
            hotel_occupancy = max(0.3, min(0.95, hotel_occupancy))

            avg_spending = 350 + np.random.normal(0, 80)

            data.append({
                "timestamp": ts,
                "visitor_count": round(max(500, visitors)),
                "hotel_occupancy": round(hotel_occupancy, 2),
                "avg_spending": round(max(200, avg_spending)),
                "attraction_popularity": round(np.random.uniform(0.4, 0.9), 2),
            })

        return pd.DataFrame(data)

    def get_source_summary(self, source_name: str, df: pd.DataFrame) -> Dict:
        """获取数据源摘要"""
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

        summary = {
            "name": source_name,
            "records": len(df),
            "time_range": {
                "start": str(df["timestamp"].min()),
                "end": str(df["timestamp"].max()),
            },
            "metrics": {},
        }

        for col in numeric_cols[:5]:
            summary["metrics"][col] = {
                "mean": round(float(df[col].mean()), 2),
                "min": round(float(df[col].min()), 2),
                "max": round(float(df[col].max()), 2),
            }

        return summary
