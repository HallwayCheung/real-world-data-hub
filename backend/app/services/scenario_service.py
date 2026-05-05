import numpy as np
import pandas as pd
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class ScenarioResult:
    name: str
    description: str
    conditions: Dict
    predictions: Dict
    impact_analysis: str
    confidence: str


class ScenarioService:
    """场景分析服务 - What-if 分析"""

    def __init__(self):
        self.scenarios = {
            "heavy_rain": {
                "name": "暴雨天气",
                "description": "模拟暴雨天气对城市运行的影响",
                "conditions": {
                    "rainfall": 30,
                    "temperature": 18,
                    "wind_speed": 25,
                    "humidity": 95,
                },
            },
            "extreme_heat": {
                "name": "极端高温",
                "description": "模拟极端高温天气对城市的影响",
                "conditions": {
                    "temperature": 40,
                    "humidity": 30,
                    "rainfall": 0,
                },
            },
            "rush_hour": {
                "name": "高峰时段",
                "description": "模拟工作日早晚高峰的城市状况",
                "conditions": {
                    "hour": 8,
                    "is_weekday": True,
                },
            },
            "major_event": {
                "name": "大型活动",
                "description": "模拟大型活动对城市的影响",
                "conditions": {
                    "event_attendance": 50000,
                    "event_type": "concert",
                },
            },
            "holiday": {
                "name": "节假日",
                "description": "模拟节假日的城市运行状况",
                "conditions": {
                    "is_weekday": False,
                    "is_holiday": True,
                },
            },
        }

    def analyze_scenario(self, scenario_id: str, base_data: Dict[str, pd.DataFrame]) -> ScenarioResult:
        """分析特定场景"""
        if scenario_id not in self.scenarios:
            return ScenarioResult(
                name="未知场景",
                description="",
                conditions={},
                predictions={},
                impact_analysis="未知场景",
                confidence="无",
            )

        scenario = self.scenarios[scenario_id]
        conditions = scenario["conditions"]

        predictions = self._calculate_predictions(conditions, base_data)
        impact = self._analyze_impact(conditions, predictions)

        return ScenarioResult(
            name=scenario["name"],
            description=scenario["description"],
            conditions=conditions,
            predictions=predictions,
            impact_analysis=impact["analysis"],
            confidence=impact["confidence"],
        )

    def _calculate_predictions(self, conditions: Dict, base_data: Dict) -> Dict:
        """计算场景下的预测"""
        predictions = {}

        # 交通影响
        if "rainfall" in conditions:
            rain = conditions["rainfall"]
            traffic_reduction = min(0.4, rain / 100)
            predictions["traffic"] = {
                "vehicle_count_change": f"-{traffic_reduction*100:.0f}%",
                "congestion_change": f"+{rain/50*100:.0f}%",
                "speed_change": f"-{rain/30*100:.0f}%",
            }

        # 温度影响
        if "temperature" in conditions:
            temp = conditions["temperature"]
            if temp > 35:
                predictions["comfort"] = {
                    "outdoor_activity": "显著减少",
                    "energy_consumption": "增加20-30%",
                    "health_risk": "中高",
                }
            elif temp < 5:
                predictions["comfort"] = {
                    "outdoor_activity": "减少",
                    "energy_consumption": "增加15-25%",
                    "health_risk": "中",
                }

        # 活动影响
        if "event_attendance" in conditions:
            attendance = conditions["event_attendance"]
            predictions["event_impact"] = {
                "traffic_increase": f"+{min(50, attendance/1000):.0f}%",
                "transit_load": f"+{min(40, attendance/1500):.0f}%",
                "parking_demand": f"+{min(60, attendance/800):.0f}%",
                "emergency_risk": "提升" if attendance > 30000 else "正常",
            }

        return predictions

    def _analyze_impact(self, conditions: Dict, predictions: Dict) -> Dict:
        """分析影响程度"""
        impact_score = 0

        if "rainfall" in conditions and conditions["rainfall"] > 20:
            impact_score += 3
        if "temperature" in conditions:
            if conditions["temperature"] > 35 or conditions["temperature"] < 0:
                impact_score += 3
        if "event_attendance" in conditions and conditions["event_attendance"] > 30000:
            impact_score += 2

        if impact_score >= 5:
            return {"analysis": "该场景可能对城市运行产生重大影响，建议提前做好应急预案。", "confidence": "较高"}
        elif impact_score >= 3:
            return {"analysis": "该场景可能对部分系统产生影响，建议关注相关指标变化。", "confidence": "中等"}
        else:
            return {"analysis": "该场景影响较小，正常运行即可。", "confidence": "较高"}

    def list_scenarios(self) -> List[Dict]:
        """列出所有可用场景"""
        return [
            {"id": key, "name": value["name"], "description": value["description"]}
            for key, value in self.scenarios.items()
        ]

    def compare_scenarios(self, scenario_ids: List[str], base_data: Dict) -> Dict:
        """对比多个场景"""
        results = {}
        for sid in scenario_ids:
            result = self.analyze_scenario(sid, base_data)
            results[sid] = {
                "name": result.name,
                "predictions": result.predictions,
                "impact": result.impact_analysis,
            }
        return results
