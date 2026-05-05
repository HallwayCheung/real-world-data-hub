import pandas as pd
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Alert:
    id: str
    timestamp: str
    level: str  # info, warning, critical
    category: str
    title: str
    message: str
    value: float
    threshold: float
    source: str


class AlertService:
    """告警服务 - 监控数据并触发告警"""

    def __init__(self):
        self.default_thresholds = {
            "weather": {
                "temperature_high": {"value": 35, "level": "warning", "unit": "°C"},
                "temperature_low": {"value": 0, "level": "warning", "unit": "°C"},
                "rainfall_heavy": {"value": 20, "level": "warning", "unit": "mm"},
                "wind_speed_high": {"value": 30, "level": "warning", "unit": "km/h"},
                "humidity_high": {"value": 90, "level": "info", "unit": "%"},
            },
            "traffic": {
                "congestion_high": {"value": 0.8, "level": "warning", "unit": ""},
                "speed_low": {"value": 25, "level": "warning", "unit": "km/h"},
                "incident_count": {"value": 3, "level": "critical", "unit": "起"},
            },
            "air_quality": {
                "aqi_high": {"value": 100, "level": "warning", "unit": ""},
                "pm25_high": {"value": 75, "level": "warning", "unit": "μg/m³"},
            },
            "energy": {
                "electricity_peak": {"value": 1000, "level": "info", "unit": "kW"},
                "carbon_high": {"value": 600, "level": "warning", "unit": "kg"},
            },
            "emergency": {
                "incident_spike": {"value": 5, "level": "critical", "unit": "起"},
                "response_time_slow": {"value": 15, "level": "warning", "unit": "分钟"},
            },
        }

    def check_alerts(
        self, data_sources: Dict[str, pd.DataFrame], custom_thresholds: Optional[Dict] = None
    ) -> List[Alert]:
        """检查所有数据源的告警"""
        alerts = []
        thresholds = custom_thresholds or self.default_thresholds

        for source_name, df in data_sources.items():
            if source_name not in thresholds:
                continue

            source_thresholds = thresholds[source_name]
            latest = df.iloc[-1] if len(df) > 0 else None

            if latest is None:
                continue

            for metric, config in source_thresholds.items():
                if metric.replace("_high", "").replace("_low", "").replace("_peak", "").replace("_heavy", "").replace("_count", "").replace("_slow", "").replace("_spike", "") in latest.index:
                    metric_key = metric.replace("_high", "").replace("_low", "").replace("_peak", "").replace("_heavy", "").replace("_count", "").replace("_slow", "").replace("_spike", "")
                    value = latest[metric_key]
                    threshold = config["value"]

                    triggered = False
                    if "_high" in metric or "_peak" in metric or "_heavy" in metric or "_spike" in metric:
                        triggered = value > threshold
                    elif "_low" in metric or "_slow" in metric:
                        triggered = value < threshold
                    elif "_count" in metric:
                        triggered = value >= threshold

                    if triggered:
                        alert = Alert(
                            id=f"{source_name}_{metric}_{datetime.now().timestamp()}",
                            timestamp=str(latest.get("timestamp", datetime.now())),
                            level=config["level"],
                            category=source_name,
                            title=self._get_alert_title(source_name, metric),
                            message=self._get_alert_message(source_name, metric, value, threshold, config.get("unit", "")),
                            value=float(value),
                            threshold=float(threshold),
                            source=source_name,
                        )
                        alerts.append(alert)

        return sorted(alerts, key=lambda x: (0 if x.level == "critical" else 1 if x.level == "warning" else 2))

    def _get_alert_title(self, source: str, metric: str) -> str:
        """生成告警标题"""
        titles = {
            "weather_temperature_high": "高温预警",
            "weather_temperature_low": "低温预警",
            "weather_rainfall_heavy": "暴雨预警",
            "weather_wind_speed_high": "大风预警",
            "weather_humidity_high": "高湿度提醒",
            "traffic_congestion_high": "交通拥堵预警",
            "traffic_speed_low": "车速过低提醒",
            "traffic_incident_count": "交通事故预警",
            "air_quality_aqi_high": "空气质量预警",
            "air_quality_pm25_high": "PM2.5超标预警",
            "energy_electricity_peak": "用电高峰提醒",
            "energy_carbon_high": "碳排放预警",
            "emergency_incident_spike": "突发事件预警",
            "emergency_response_time_slow": "应急响应延迟",
        }
        return titles.get(f"{source}_{metric}", f"{source} 异常")

    def _get_alert_message(self, source: str, metric: str, value: float, threshold: float, unit: str) -> str:
        """生成告警消息"""
        return f"当前值 {value:.1f}{unit} 超过阈值 {threshold:.1f}{unit}，请关注。"

    def get_alert_summary(self, alerts: List[Alert]) -> Dict:
        """获取告警摘要"""
        if not alerts:
            return {
                "total": 0,
                "critical": 0,
                "warning": 0,
                "info": 0,
                "summary": "当前所有指标正常，无告警。",
            }

        critical = sum(1 for a in alerts if a.level == "critical")
        warning = sum(1 for a in alerts if a.level == "warning")
        info = sum(1 for a in alerts if a.level == "info")

        summary = f"共 {len(alerts)} 条告警"
        if critical > 0:
            summary += f"，其中 {critical} 条严重告警需要立即处理"
        elif warning > 0:
            summary += f"，其中 {warning} 条警告需要关注"

        return {
            "total": len(alerts),
            "critical": critical,
            "warning": warning,
            "info": info,
            "summary": summary,
            "top_alerts": [
                {
                    "title": a.title,
                    "message": a.message,
                    "level": a.level,
                    "source": a.source,
                    "timestamp": a.timestamp,
                }
                for a in alerts[:5]
            ],
        }
