import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Anomaly:
    timestamp: str
    variable: str
    value: float
    expected_range: Tuple[float, float]
    severity: str
    description: str


class AnomalyDetector:
    """异常检测服务"""

    def __init__(self, z_threshold: float = 2.5):
        self.z_threshold = z_threshold

    def detect_anomalies(
        self, df: pd.DataFrame, variables: List[str]
    ) -> List[Anomaly]:
        """检测数据异常"""
        anomalies = []

        for var in variables:
            if var not in df.columns:
                continue

            values = df[var].dropna()
            if len(values) < 10:
                continue

            mean = values.mean()
            std = values.std()

            if std == 0:
                continue

            z_scores = np.abs((values - mean) / std)

            anomaly_mask = z_scores > self.z_threshold
            anomaly_indices = values[anomaly_mask].index

            for idx in anomaly_indices:
                value = values[idx]
                z_score = z_scores[idx]

                if z_score > 3.5:
                    severity = "严重"
                elif z_score > 3.0:
                    severity = "中等"
                else:
                    severity = "轻微"

                expected_low = mean - self.z_threshold * std
                expected_high = mean + self.z_threshold * std

                description = self._generate_anomaly_description(
                    var, value, expected_low, expected_high, severity
                )

                timestamp = df.loc[idx, "timestamp"] if "timestamp" in df.columns else str(idx)

                anomalies.append(
                    Anomaly(
                        timestamp=str(timestamp),
                        variable=var,
                        value=round(float(value), 2),
                        expected_range=(round(expected_low, 2), round(expected_high, 2)),
                        severity=severity,
                        description=description,
                    )
                )

        return sorted(anomalies, key=lambda x: x.timestamp, reverse=True)

    def _generate_anomaly_description(
        self,
        variable: str,
        value: float,
        expected_low: float,
        expected_high: float,
        severity: str,
    ) -> str:
        """生成异常描述"""
        var_names = {
            "temperature": "温度",
            "humidity": "湿度",
            "rainfall": "降雨量",
            "wind_speed": "风速",
            "vehicle_count": "车流量",
            "average_speed": "平均速度",
            "congestion_level": "拥堵指数",
        }

        var_name = var_names.get(variable, variable)

        if value > expected_high:
            direction = "高于"
            reason = self._guess_reason(variable, "high")
        else:
            direction = "低于"
            reason = self._guess_reason(variable, "low")

        return (
            f"{var_name}数据出现{severity}异常，当前值{value:.1f}{direction}"
            f"正常范围（{expected_low:.1f} - {expected_high:.1f}）。{reason}"
        )

    def _guess_reason(self, variable: str, direction: str) -> str:
        """推测异常原因"""
        reasons = {
            "temperature": {
                "high": "可能是热浪或城市热岛效应导致",
                "low": "可能是寒潮或冷空气南下导致",
            },
            "rainfall": {
                "high": "可能是暴雨或强对流天气",
                "low": "数据记录时段可能较为干燥",
            },
            "vehicle_count": {
                "high": "可能是节假日、大型活动或交通管制解除",
                "low": "可能是恶劣天气、交通管制或重大事件影响",
            },
            "congestion_level": {
                "high": "可能是交通事故、道路施工或高峰时段叠加",
                "low": "可能是深夜时段或交通管制效果",
            },
        }

        var_reasons = reasons.get(variable, {})
        return var_reasons.get(direction, "需要进一步调查具体原因")

    def get_anomaly_summary(self, anomalies: List[Anomaly]) -> Dict:
        """生成异常摘要"""
        if not anomalies:
            return {
                "total_count": 0,
                "summary": "在分析时段内，各项指标均在正常范围内波动，未发现明显异常。",
            }

        severity_counts = {}
        variable_counts = {}

        for a in anomalies:
            severity_counts[a.severity] = severity_counts.get(a.severity, 0) + 1
            variable_counts[a.variable] = variable_counts.get(a.variable, 0) + 1

        most_problematic = max(variable_counts, key=variable_counts.get)

        var_names = {
            "temperature": "温度",
            "humidity": "湿度",
            "rainfall": "降雨量",
            "wind_speed": "风速",
            "vehicle_count": "车流量",
            "average_speed": "平均速度",
            "congestion_level": "拥堵指数",
        }

        summary = (
            f"共检测到 {len(anomalies)} 个异常数据点。"
            f"其中{var_names.get(most_problematic, most_problematic)}出现异常最多。"
        )

        if severity_counts.get("严重", 0) > 0:
            summary += f"有 {severity_counts['严重']} 个严重异常需要重点关注。"

        return {
            "total_count": len(anomalies),
            "severity_counts": severity_counts,
            "variable_counts": variable_counts,
            "summary": summary,
        }
