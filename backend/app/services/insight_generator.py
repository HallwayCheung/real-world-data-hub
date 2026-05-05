import random
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class Insight:
    category: str
    title: str
    content: str
    confidence: str
    supporting_data: Dict


class InsightGenerator:
    """AI洞察生成器 - 生成自然语言数据分析"""

    def __init__(self):
        self.phrase_variations = {
            "positive_correlation": [
                "呈现出正向关联",
                "表现出同步上升的趋势",
                "存在一定的正相关性",
                "在变化方向上大体一致",
            ],
            "negative_correlation": [
                "呈现出反向变动的特征",
                "表现出此消彼长的关系",
                "存在一定的负相关性",
                "在变化趋势上相反",
            ],
            "strong": [
                "关联性较强",
                "关联非常显著",
                "存在明显的关联",
                "关系比较紧密",
            ],
            "moderate": [
                "关联性中等",
                "存在一定关联",
                "关系尚可",
                "关联度一般",
            ],
            "weak": [
                "关联性较弱",
                "关系不太明显",
                "关联度有限",
                "可能受其他因素影响较大",
            ],
            "rain_traffic": [
                "降雨可能导致部分出行计划取消或推迟",
                "雨天通常会降低人们的出行意愿",
                "恶劣天气条件可能对交通产生抑制作用",
                "降雨可能使得部分驾驶员选择其他出行方式",
            ],
            "temp_traffic": [
                "温度变化可能影响人们的出行偏好",
                "极端温度条件可能改变交通模式",
                "气温舒适度与出行意愿可能存在一定关联",
            ],
            "lag_effect": [
                "这种影响可能存在一定的时间滞后",
                "效果可能不会立即显现",
                "存在延迟反应的特征",
                "响应可能需要一定时间才能体现",
            ],
        }

    def generate_weather_traffic_insight(self, analysis_data: Dict) -> List[Insight]:
        """生成天气与交通关系的洞察"""
        insights = []
        correlations = analysis_data.get("correlations", {})
        lag_analysis = analysis_data.get("lag_analysis", {})

        rainfall_vehicle_corr = correlations.get("rainfall_vs_vehicle_count", {})
        if rainfall_vehicle_corr:
            corr = rainfall_vehicle_corr.get("correlation", 0)
            if corr < -0.3:
                content = self._generate_rain_traffic_insight(corr)
                insights.append(
                    Insight(
                        category="weather_impact",
                        title="降雨与交通流量的关系",
                        content=content,
                        confidence="中等" if abs(corr) < 0.5 else "较高",
                        supporting_data={
                            "correlation": corr,
                            "p_value": rainfall_vehicle_corr.get("p_value"),
                        },
                    )
                )

        temp_vehicle_corr = correlations.get("temperature_vs_vehicle_count", {})
        if temp_vehicle_corr:
            corr = temp_vehicle_corr.get("correlation", 0)
            if abs(corr) > 0.2:
                content = self._generate_temp_traffic_insight(corr)
                insights.append(
                    Insight(
                        category="temperature_effect",
                        title="温度与出行的关系",
                        content=content,
                        confidence="中等",
                        supporting_data={"correlation": corr},
                    )
                )

        rainfall_congestion_corr = correlations.get("rainfall_vs_congestion_level", {})
        if rainfall_congestion_corr:
            corr = rainfall_congestion_corr.get("correlation", 0)
            if abs(corr) > 0.2:
                content = self._generate_congestion_insight(corr)
                insights.append(
                    Insight(
                        category="congestion_analysis",
                        title="降雨对交通拥堵的影响",
                        content=content,
                        confidence="中等",
                        supporting_data={"correlation": corr},
                    )
                )

        lag_key = "rainfall_leads_vehicle_count"
        if lag_key in lag_analysis:
            lag_data = lag_analysis[lag_key]
            content = self._generate_lag_insight(lag_data)
            insights.append(
                Insight(
                    category="temporal_pattern",
                    title="降雨影响的时间特征",
                    content=content,
                    confidence="中等偏低",
                    supporting_data=lag_data,
                )
            )

        summary = self._generate_summary_insight(insights)
        insights.insert(0, summary)

        return insights

    def _generate_rain_traffic_insight(self, correlation: float) -> str:
        """生成降雨与交通的洞察"""
        strength_phrase = self._get_strength_phrase(abs(correlation))
        direction_phrase = random.choice(
            self.phrase_variations["negative_correlation"]
        )
        rain_effect = random.choice(self.phrase_variations["rain_traffic"])

        templates = [
            f"从数据来看，降雨量与交通流量之间{direction_phrase}，{strength_phrase}。{rain_effect}。不过，这种关系也可能受到其他因素的调节，比如城市排水系统的效率、公共交通的便利程度等。",
            f"分析发现降雨量与车流量呈负相关关系，相关系数约为{abs(correlation):.2f}。{rain_effect}。当然，这只是基于历史数据的推测，实际情况可能因城市和季节而异。",
            f"数据显示降雨对交通有一定影响。当降雨量增加时，道路上的车辆数量可能会相应减少。{rain_effect}。但需要注意的是，这种关联并非绝对，还可能受到工作日/周末、具体时段等因素的影响。",
        ]

        return random.choice(templates)

    def _generate_temp_traffic_insight(self, correlation: float) -> str:
        """生成温度与交通的洞察"""
        strength_phrase = self._get_strength_phrase(abs(correlation))
        temp_effect = random.choice(self.phrase_variations["temp_traffic"])

        if correlation > 0:
            direction = "温度升高时，交通流量可能略有增加"
            reason = "可能是由于温暖的天气更适宜出行"
        else:
            direction = "温度升高时，交通流量可能有所下降"
            reason = "可能是因为高温天气下人们减少了不必要的外出"

        return f"从数据中可以观察到，气温与交通流量之间存在一定的关联。{direction}，{strength_phrase}。{temp_effect}，{reason}。当然，这只是一个初步的观察，还需要更多数据来验证。"

    def _generate_congestion_insight(self, correlation: float) -> str:
        """生成拥堵洞察"""
        if correlation > 0:
            return "数据表明降雨与交通拥堵之间可能存在正向关联。一种可能的解释是，雨天会导致道路通行能力下降，车速减慢，从而加剧拥堵。不过，这也可能与雨天出行车辆减少的效应相互抵消，具体情况取决于降雨强度和持续时间。"
        else:
            return "有趣的是，数据显示降雨与拥堵之间呈负相关。这可能是因为雨天出行车辆减少，反而缓解了部分路段的拥堵。当然，这种现象可能因路段和时段而异，大雨时某些路段的拥堵情况可能反而更严重。"

    def _generate_lag_insight(self, lag_data: Dict) -> str:
        """生成滞后关系洞察"""
        lag = lag_data.get("best_lag", 0)
        corr = lag_data.get("correlation", 0)

        if lag == 0:
            timing = "降雨和交通流量的变化几乎是同步的"
            implication = "这可能意味着人们对天气变化的反应比较迅速"
        elif lag > 0:
            timing = f"降雨的影响可能在{lag}个小时后才充分体现"
            implication = "这可能反映了人们需要一定时间来调整出行计划"
        else:
            timing = f"交通流量的变化似乎领先于降雨变化约{abs(lag)}个小时"
            implication = "这可能与天气预报的提前效应有关"

        lag_phrase = random.choice(self.phrase_variations["lag_effect"])

        return f"通过滞后分析发现，{timing}。{lag_phrase}。{implication}。不过，滞后关系的分析结果可能受到数据粒度和样本量的影响，建议谨慎解读。"

    def _generate_summary_insight(self, insights: List[Insight]) -> Insight:
        """生成总结性洞察"""
        if not insights:
            content = "目前数据量有限，尚无法得出可靠的结论。建议持续收集更多数据以进行更深入的分析。"
        else:
            key_findings = []
            for insight in insights[:3]:
                if insight.category == "weather_impact":
                    key_findings.append("降雨对交通有明显影响")
                elif insight.category == "temperature_effect":
                    key_findings.append("气温与出行存在关联")
                elif insight.category == "temporal_pattern":
                    key_findings.append("存在时间滞后效应")

            findings_text = "、".join(key_findings) if key_findings else "初步发现了一些关联"

            content = f"基于对天气和交通数据的分析，{findings_text}。这些发现可能对交通管理和出行规划有一定参考价值。当然，数据分析师的直觉告诉我，实际情况往往比数据呈现的更复杂，建议结合更多维度的信息来做决策。"

        return Insight(
            category="summary",
            title="整体分析摘要",
            content=content,
            confidence="中等",
            supporting_data={"insights_count": len(insights)},
        )

    def _get_strength_phrase(self, abs_correlation: float) -> str:
        """根据相关系数强度获取描述短语"""
        if abs_correlation > 0.6:
            return random.choice(self.phrase_variations["strong"])
        elif abs_correlation > 0.4:
            return random.choice(self.phrase_variations["moderate"])
        else:
            return random.choice(self.phrase_variations["weak"])

    def generate_prediction_insight(
        self, predicted_value: float, context: str
    ) -> str:
        """生成预测结果的洞察"""
        templates = [
            f"根据历史数据模式，预测{context}约为{predicted_value:.0f}。不过，预测总是有不确定性的，实际值可能会有波动。建议将此预测作为参考，而非绝对依据。",
            f"基于当前数据趋势分析，{context}的预测值在{predicted_value:.0f}左右。需要注意的是，这个预测假设历史模式会延续，但现实中可能会有意外因素影响结果。",
            f"从数据模式来看，{context}可能会在{predicted_value:.0f}附近。当然，预测存在固有的不确定性，建议结合其他信息源来做出决策。",
        ]
        return random.choice(templates)
