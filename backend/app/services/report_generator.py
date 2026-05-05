import pandas as pd
from typing import Dict, List
from datetime import datetime


class ReportGenerator:
    """数据分析报告生成器"""

    def generate_daily_report(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> Dict:
        """生成每日分析报告"""
        weather_stats = self._calculate_weather_stats(weather_df)
        traffic_stats = self._calculate_traffic_stats(traffic_df)
        key_findings = self._extract_key_findings(weather_df, traffic_df)

        return {
            "report_type": "daily_analysis",
            "generated_at": datetime.now().isoformat(),
            "period": {
                "start": str(weather_df["timestamp"].min()),
                "end": str(weather_df["timestamp"].max()),
            },
            "weather_summary": weather_stats,
            "traffic_summary": traffic_stats,
            "key_findings": key_findings,
            "recommendations": self._generate_recommendations(
                weather_stats, traffic_stats
            ),
        }

    def _calculate_weather_stats(self, df: pd.DataFrame) -> Dict:
        """计算天气统计"""
        return {
            "temperature": {
                "average": round(df["temperature"].mean(), 1),
                "min": round(df["temperature"].min(), 1),
                "max": round(df["temperature"].max(), 1),
                "std": round(df["temperature"].std(), 1),
            },
            "humidity": {
                "average": round(df["humidity"].mean(), 1),
                "min": round(df["humidity"].min(), 1),
                "max": round(df["humidity"].max(), 1),
            },
            "rainfall": {
                "total": round(df["rainfall"].sum(), 1),
                "rainy_hours": int((df["rainfall"] > 0).sum()),
                "heavy_rain_hours": int((df["rainfall"] > 10).sum()),
                "max_intensity": round(df["rainfall"].max(), 1),
            },
            "wind": {
                "average": round(df["wind_speed"].mean(), 1),
                "max": round(df["wind_speed"].max(), 1),
            },
            "dominant_condition": df["weather_condition"].mode().iloc[0],
        }

    def _calculate_traffic_stats(self, df: pd.DataFrame) -> Dict:
        """计算交通统计"""
        df_copy = df.copy()
        df_copy["hour"] = pd.to_datetime(df_copy["timestamp"]).dt.hour

        hourly_avg = df_copy.groupby("hour")["vehicle_count"].mean()
        peak_hour = hourly_avg.idxmax()

        return {
            "vehicle_count": {
                "average": int(df["vehicle_count"].mean()),
                "min": int(df["vehicle_count"].min()),
                "max": int(df["vehicle_count"].max()),
                "total": int(df["vehicle_count"].sum()),
            },
            "speed": {
                "average": round(df["average_speed"].mean(), 1),
                "min": round(df["average_speed"].min(), 1),
                "max": round(df["average_speed"].max(), 1),
            },
            "congestion": {
                "average": round(df["congestion_level"].mean(), 2),
                "peak": round(df["congestion_level"].max(), 2),
                "congested_hours": int((df["congestion_level"] > 0.6).sum()),
            },
            "peak_hour": int(peak_hour),
            "peak_hour_avg_vehicles": int(hourly_avg[peak_hour]),
        }

    def _extract_key_findings(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> List[str]:
        """提取关键发现"""
        findings = []

        avg_rain = weather_df["rainfall"].mean()
        if avg_rain > 5:
            findings.append("分析期间降雨较为频繁，可能对交通出行产生了一定影响")

        avg_congestion = traffic_df["congestion_level"].mean()
        if avg_congestion > 0.5:
            findings.append("整体交通拥堵程度较高，建议关注高峰时段的出行规划")

        temp_range = weather_df["temperature"].max() - weather_df["temperature"].min()
        if temp_range > 15:
            findings.append(f"温度波动较大（{temp_range:.1f}°C），可能影响出行舒适度")

        heavy_traffic_ratio = (traffic_df["vehicle_count"] > 800).mean()
        if heavy_traffic_ratio > 0.3:
            findings.append(f"约 {heavy_traffic_ratio*100:.0f}% 的时段车流量较大")

        if not findings:
            findings.append("各项指标整体平稳，未发现显著异常")

        return findings

    def _generate_recommendations(
        self, weather_stats: Dict, traffic_stats: Dict
    ) -> List[str]:
        """生成建议"""
        recommendations = []

        if weather_stats["rainfall"]["total"] > 50:
            recommendations.append("近期降雨较多，建议提前规划出行路线，关注道路积水信息")

        if traffic_stats["congestion"]["congested_hours"] > 12:
            recommendations.append(
                f"高峰拥堵时段较多，建议避开 {traffic_stats['peak_hour']}:00 前后出行"
            )

        if traffic_stats["speed"]["average"] < 40:
            recommendations.append("平均车速较低，建议优先选择公共交通或错峰出行")

        if weather_stats["wind"]["max"] > 30:
            recommendations.append("风力较大，户外活动请注意安全")

        if not recommendations:
            recommendations.append("当前各项指标正常，可按常规计划出行")

        return recommendations

    def format_report_text(self, report: Dict) -> str:
        """格式化报告为文本"""
        lines = []
        lines.append("=" * 50)
        lines.append("数据分析报告")
        lines.append("=" * 50)
        lines.append("")

        lines.append("【天气概况】")
        ws = report["weather_summary"]
        lines.append(f"  平均温度: {ws['temperature']['average']}°C")
        lines.append(f"  温度范围: {ws['temperature']['min']}°C ~ {ws['temperature']['max']}°C")
        lines.append(f"  总降雨量: {ws['rainfall']['total']}mm")
        lines.append(f"  主要天气: {ws['dominant_condition']}")
        lines.append("")

        lines.append("【交通概况】")
        ts = report["traffic_summary"]
        lines.append(f"  平均车流量: {ts['vehicle_count']['average']} 辆/小时")
        lines.append(f"  平均速度: {ts['speed']['average']} km/h")
        lines.append(f"  高峰时段: {ts['peak_hour']}:00")
        lines.append(f"  拥堵时段数: {ts['congestion']['congested_hours']} 小时")
        lines.append("")

        lines.append("【关键发现】")
        for i, finding in enumerate(report["key_findings"], 1):
            lines.append(f"  {i}. {finding}")
        lines.append("")

        lines.append("【建议】")
        for i, rec in enumerate(report["recommendations"], 1):
            lines.append(f"  {i}. {rec}")

        return "\n".join(lines)
