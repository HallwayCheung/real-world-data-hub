import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class PredictionResult:
    predicted_value: float
    confidence_lower: float
    confidence_upper: float
    feature_importance: Dict[str, float]
    model_score: float
    interpretation: str


class PredictionService:
    """交通流量预测服务"""

    def __init__(self):
        self.model = None
        self.poly_features = None
        self.feature_names = []

    def prepare_features(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> Tuple[np.ndarray, np.ndarray]:
        """准备训练特征"""
        aligned_weather, aligned_traffic = self._align_data(weather_df, traffic_df)

        features = pd.DataFrame()
        features["hour"] = aligned_weather["timestamp"].dt.hour
        features["day_of_week"] = aligned_weather["timestamp"].dt.dayofweek
        features["temperature"] = aligned_weather["temperature"].values
        features["humidity"] = aligned_weather["humidity"].values
        features["rainfall"] = aligned_weather["rainfall"].values
        features["wind_speed"] = aligned_weather["wind_speed"].values

        features["is_rush_hour"] = (
            ((features["hour"] >= 7) & (features["hour"] <= 9))
            | ((features["hour"] >= 17) & (features["hour"] <= 19))
        ).astype(int)

        features["is_weekday"] = (features["day_of_week"] < 5).astype(int)

        self.feature_names = features.columns.tolist()
        X = features.values
        y = aligned_traffic["vehicle_count"].values

        return X, y

    def _align_data(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """对齐数据"""
        weather_df = weather_df.copy()
        traffic_df = traffic_df.copy()

        weather_df["timestamp"] = pd.to_datetime(weather_df["timestamp"])
        traffic_df["timestamp"] = pd.to_datetime(traffic_df["timestamp"])

        weather_df = weather_df.sort_values("timestamp").reset_index(drop=True)
        traffic_df = traffic_df.sort_values("timestamp").reset_index(drop=True)

        min_len = min(len(weather_df), len(traffic_df))
        return weather_df.head(min_len), traffic_df.head(min_len)

    def train_model(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> Dict:
        """训练预测模型"""
        X, y = self.prepare_features(weather_df, traffic_df)

        self.poly_features = PolynomialFeatures(degree=2, include_bias=False)
        X_poly = self.poly_features.fit_transform(X)

        self.model = LinearRegression()
        self.model.fit(X_poly, y)

        train_score = self.model.score(X_poly, y)

        predictions = self.model.predict(X_poly)
        residuals = y - predictions
        std_residual = np.std(residuals)

        feature_importance = {}
        feature_names_poly = self.poly_features.get_feature_names_out(
            self.feature_names
        )
        coefficients = self.model.coef_
        for name, coef in zip(feature_names_poly, coefficients):
            if name in self.feature_names:
                feature_importance[name] = round(abs(coef), 4)

        total_importance = sum(feature_importance.values())
        if total_importance > 0:
            feature_importance = {
                k: round(v / total_importance, 4)
                for k, v in feature_importance.items()
            }

        return {
            "model_score": round(train_score, 4),
            "std_residual": round(std_residual, 2),
            "feature_importance": feature_importance,
            "training_samples": len(X),
        }

    def predict(
        self, weather_conditions: Dict, time_context: Optional[Dict] = None
    ) -> PredictionResult:
        """进行预测"""
        if self.model is None:
            raise ValueError("模型尚未训练")

        if time_context is None:
            from datetime import datetime

            now = datetime.now()
            time_context = {
                "hour": now.hour,
                "day_of_week": now.weekday(),
            }

        features = np.array(
            [
                [
                    time_context.get("hour", 12),
                    time_context.get("day_of_week", 0),
                    weather_conditions.get("temperature", 20),
                    weather_conditions.get("humidity", 60),
                    weather_conditions.get("rainfall", 0),
                    weather_conditions.get("wind_speed", 10),
                    1
                    if time_context.get("hour", 12) in [7, 8, 9, 17, 18, 19]
                    else 0,
                    1 if time_context.get("day_of_week", 0) < 5 else 0,
                ]
            ]
        )

        features_poly = self.poly_features.transform(features)
        prediction = self.model.predict(features_poly)[0]

        prediction = max(50, int(prediction))

        confidence_range = prediction * 0.15
        confidence_lower = max(0, prediction - confidence_range)
        confidence_upper = prediction + confidence_range

        feature_importance = self._get_feature_importance_for_prediction(
            weather_conditions
        )

        interpretation = self._generate_prediction_interpretation(
            prediction, weather_conditions, time_context
        )

        return PredictionResult(
            predicted_value=prediction,
            confidence_lower=round(confidence_lower, 0),
            confidence_upper=round(confidence_upper, 0),
            feature_importance=feature_importance,
            model_score=round(self.model.score(
                self.poly_features.transform(
                    np.zeros((1, len(self.feature_names)))
                ),
                [0]
            ), 4),
            interpretation=interpretation,
        )

    def _get_feature_importance_for_prediction(
        self, weather_conditions: Dict
    ) -> Dict[str, float]:
        """获取当前预测的特征重要性"""
        importance = {}
        if weather_conditions.get("rainfall", 0) > 5:
            importance["rainfall"] = 0.35
        if weather_conditions.get("temperature", 20) < 5 or \
           weather_conditions.get("temperature", 20) > 30:
            importance["temperature"] = 0.25

        importance.setdefault("time_of_day", 0.20)
        importance.setdefault("day_type", 0.15)

        total = sum(importance.values())
        if total > 0:
            importance = {k: round(v / total, 2) for k, v in importance.items()}

        return importance

    def _generate_prediction_interpretation(
        self,
        prediction: float,
        weather_conditions: Dict,
        time_context: Dict,
    ) -> str:
        """生成预测解释"""
        hour = time_context.get("hour", 12)
        is_weekday = time_context.get("day_of_week", 0) < 5
        rainfall = weather_conditions.get("rainfall", 0)
        temperature = weather_conditions.get("temperature", 20)

        factors = []

        if 7 <= hour <= 9:
            factors.append("当前处于早高峰时段")
        elif 17 <= hour <= 19:
            factors.append("当前处于晚高峰时段")
        elif 22 <= hour or hour <= 5:
            factors.append("当前处于深夜/凌晨时段")

        if rainfall > 5:
            factors.append(f"降雨量为{rainfall}mm，可能抑制出行")
        elif rainfall > 0:
            factors.append("有少量降雨")

        if temperature < 5:
            factors.append("低温可能影响出行意愿")
        elif temperature > 30:
            factors.append("高温可能减少非必要出行")

        if is_weekday:
            factors.append("今天是工作日")
        else:
            factors.append("今天是周末")

        factors_text = "，".join(factors) if factors else "综合考虑各项因素"

        return f"预测车流量约为{int(prediction)}辆。{factors_text}。需要说明的是，这个预测基于历史数据模式，实际情况可能因突发事件或其他不可预见因素而有所不同。"
