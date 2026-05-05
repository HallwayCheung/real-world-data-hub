import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime, timedelta


class ComparisonService:
    """数据对比服务 - 支持时间对比和维度对比"""

    def __init__(self):
        pass

    def compare_time_periods(
        self, df: pd.DataFrame, period1_start: str, period1_end: str, period2_start: str, period2_end: str
    ) -> Dict:
        """对比两个时间段的数据"""
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        period1 = df[(df["timestamp"] >= period1_start) & (df["timestamp"] <= period1_end)]
        period2 = df[(df["timestamp"] >= period2_start) & (df["timestamp"] <= period2_end)]

        numeric_cols = df.select_dtypes(include=[np.number]).columns

        comparisons = {}
        for col in numeric_cols:
            if col in period1.columns and col in period2.columns:
                mean1 = period1[col].mean()
                mean2 = period2[col].mean()

                if mean1 != 0:
                    change_pct = ((mean2 - mean1) / abs(mean1)) * 100
                else:
                    change_pct = 0

                comparisons[col] = {
                    "period1_mean": round(float(mean1), 2),
                    "period2_mean": round(float(mean2), 2),
                    "change": round(float(mean2 - mean1), 2),
                    "change_pct": round(float(change_pct), 1),
                    "trend": "上升" if change_pct > 5 else "下降" if change_pct < -5 else "稳定",
                }

        return {
            "period1": {"start": period1_start, "end": period1_end, "records": len(period1)},
            "period2": {"start": period2_start, "end": period2_end, "records": len(period2)},
            "comparisons": comparisons,
            "summary": self._generate_comparison_summary(comparisons),
        }

    def compare_weekday_weekend(self, df: pd.DataFrame) -> Dict:
        """对比工作日和周末数据"""
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["is_weekday"] = df["timestamp"].dt.dayofweek < 5

        weekday = df[df["is_weekday"]]
        weekend = df[~df["is_weekday"]]

        numeric_cols = df.select_dtypes(include=[np.number]).columns
        comparisons = {}

        for col in numeric_cols:
            if col in weekday.columns:
                weekday_mean = weekday[col].mean()
                weekend_mean = weekend[col].mean()

                if weekday_mean != 0:
                    diff_pct = ((weekend_mean - weekday_mean) / abs(weekday_mean)) * 100
                else:
                    diff_pct = 0

                comparisons[col] = {
                    "weekday_mean": round(float(weekday_mean), 2),
                    "weekend_mean": round(float(weekend_mean), 2),
                    "difference_pct": round(float(diff_pct), 1),
                    "pattern": "周末更高" if diff_pct > 10 else "工作日更高" if diff_pct < -10 else "基本持平",
                }

        return {
            "weekday_records": len(weekday),
            "weekend_records": len(weekend),
            "comparisons": comparisons,
        }

    def compare_hourly_patterns(self, df: pd.DataFrame, metric: str) -> Dict:
        """对比每小时的数据模式"""
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["hour"] = df["timestamp"].dt.hour
        df["is_weekday"] = df["timestamp"].dt.dayofweek < 5

        weekday_hourly = df[df["is_weekday"]].groupby("hour")[metric].mean()
        weekend_hourly = df[~df["is_weekday"]].groupby("hour")[metric].mean()

        peak_weekday_hour = weekday_hourly.idxmax()
        peak_weekend_hour = weekend_hourly.idxmax()
        lowest_weekday_hour = weekday_hourly.idxmin()

        return {
            "metric": metric,
            "weekday_pattern": {str(h): round(float(v), 2) for h, v in weekday_hourly.items()},
            "weekend_pattern": {str(h): round(float(v), 2) for h, v in weekend_hourly.items()},
            "insights": {
                "weekday_peak": f"{peak_weekday_hour}:00",
                "weekend_peak": f"{peak_weekend_hour}:00",
                "weekday_low": f"{lowest_weekday_hour}:00",
                "peak_difference": f"{abs(weekday_hourly[peak_weekday_hour] - weekend_hourly[peak_weekend_hour]):.0f}",
            },
        }

    def _generate_comparison_summary(self, comparisons: Dict) -> str:
        """生成对比摘要"""
        increasing = [k for k, v in comparisons.items() if v["trend"] == "上升"]
        decreasing = [k for k, v in comparisons.items() if v["trend"] == "下降"]

        summary_parts = []
        if increasing:
            summary_parts.append(f"上升指标: {', '.join(increasing[:3])}")
        if decreasing:
            summary_parts.append(f"下降指标: {', '.join(decreasing[:3])}")

        return "；".join(summary_parts) if summary_parts else "各项指标基本稳定"
