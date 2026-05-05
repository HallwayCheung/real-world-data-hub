import numpy as np
import pandas as pd
from scipy import stats
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class CorrelationResult:
    variable1: str
    variable2: str
    correlation: float
    p_value: float
    interpretation: str
    strength: str


@dataclass
class LagResult:
    variable1: str
    variable2: str
    best_lag: int
    correlation_at_best_lag: float
    all_lags: Dict[int, float]
    interpretation: str


class AnalysisEngine:
    """数据分析引擎，提供相关性和滞后关系分析"""

    def __init__(self):
        self.correlation_thresholds = {
            (0.8, 1.0): "强正相关",
            (0.6, 0.8): "中等正相关",
            (0.4, 0.6): "弱正相关",
            (0.2, 0.4): "极弱正相关",
            (-0.2, 0.2): "几乎无相关",
            (-0.4, -0.2): "极弱负相关",
            (-0.6, -0.4): "弱负相关",
            (-0.8, -0.6): "中等负相关",
            (-1.0, -0.8): "强负相关",
        }

    def align_time_series(
        self, df1: pd.DataFrame, df2: pd.DataFrame, time_col: str = "timestamp"
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """对齐两个时间序列数据"""
        df1 = df1.copy()
        df2 = df2.copy()

        df1[time_col] = pd.to_datetime(df1[time_col])
        df2[time_col] = pd.to_datetime(df2[time_col])

        df1 = df1.set_index(time_col).sort_index()
        df2 = df2.set_index(time_col).sort_index()

        common_start = max(df1.index.min(), df2.index.min())
        common_end = min(df1.index.max(), df2.index.max())

        df1_aligned = df1.loc[common_start:common_end].reset_index()
        df2_aligned = df2.loc[common_start:common_end].reset_index()

        return df1_aligned, df2_aligned

    def calculate_pearson_correlation(
        self, x: pd.Series, y: pd.Series, var1_name: str, var2_name: str
    ) -> CorrelationResult:
        """计算Pearson相关系数"""
        valid_mask = ~(np.isnan(x) | np.isnan(y))
        x_clean = x[valid_mask]
        y_clean = y[valid_mask]

        correlation, p_value = stats.pearsonr(x_clean, y_clean)

        strength = self._get_correlation_strength(correlation)
        interpretation = self._interpret_correlation(
            var1_name, var2_name, correlation, p_value
        )

        return CorrelationResult(
            variable1=var1_name,
            variable2=var2_name,
            correlation=round(correlation, 4),
            p_value=round(p_value, 6),
            interpretation=interpretation,
            strength=strength,
        )

    def _get_correlation_strength(self, correlation: float) -> str:
        """获取相关性强度描述"""
        abs_corr = abs(correlation)
        for (low, high), strength in self.correlation_thresholds.items():
            if low <= abs_corr < high:
                return strength
        return "未知"

    def _interpret_correlation(
        self, var1: str, var2: str, correlation: float, p_value: float
    ) -> str:
        """生成相关性解释"""
        strength = self._get_correlation_strength(correlation)
        direction = "正" if correlation > 0 else "负"

        if p_value < 0.01:
            significance = "这种关联在统计上非常显著"
        elif p_value < 0.05:
            significance = "这种关联在统计上显著"
        else:
            significance = "但这种关联的统计显著性不够强，可能需要更多数据验证"

        abs_corr = abs(correlation)
        if abs_corr > 0.7:
            insight = f"这表明{var1}和{var2}之间可能存在较强的因果关系"
        elif abs_corr > 0.4:
            insight = f"这暗示{var1}的变化可能会影响{var2}"
        else:
            insight = f"{var1}和{var2}之间的关联较弱，可能受到其他因素的影响"

        return f"{var1}与{var2}呈{strength}（r={correlation:.3f}）。{significance}。{insight}。"

    def analyze_lag_relationship(
        self,
        x: pd.Series,
        y: pd.Series,
        var1_name: str,
        var2_name: str,
        max_lag: int = 12,
    ) -> LagResult:
        """分析滞后关系"""
        correlations = {}

        for lag in range(-max_lag, max_lag + 1):
            if lag > 0:
                x_series = x.iloc[lag:]
                y_series = y.iloc[: len(x_series)]
            elif lag < 0:
                y_series = y.iloc[-lag:]
                x_series = x.iloc[: len(y_series)]
            else:
                x_series = x
                y_series = y

            min_len = min(len(x_series), len(y_series))
            if min_len > 10:
                corr, _ = stats.pearsonr(
                    x_series.iloc[:min_len], y_series.iloc[:min_len]
                )
                correlations[lag] = round(corr, 4)

        best_lag = max(correlations, key=lambda k: abs(correlations[k]))
        best_corr = correlations[best_lag]

        interpretation = self._interpret_lag(
            var1_name, var2_name, best_lag, best_corr
        )

        return LagResult(
            variable1=var1_name,
            variable2=var2_name,
            best_lag=best_lag,
            correlation_at_best_lag=best_corr,
            all_lags=correlations,
            interpretation=interpretation,
        )

    def _interpret_lag(
        self, var1: str, var2: str, lag: int, correlation: float
    ) -> str:
        """生成滞后关系解释"""
        abs_corr = abs(correlation)
        direction = "正" if correlation > 0 else "负"

        if lag == 0:
            timing = "同时发生"
        elif lag > 0:
            timing = f"{var1}的变化可能领先{var2}约{abs(lag)}个时间单位"
        else:
            timing = f"{var2}的变化可能领先{var1}约{abs(lag)}个时间单位"

        if abs_corr > 0.6:
            strength = "存在较强的滞后关联"
        elif abs_corr > 0.4:
            strength = "存在一定的滞后关联"
        else:
            strength = "滞后关联较弱"

        return f"分析发现{var1}和{var2}之间{strength}。{timing}，这可能暗示了两者之间的因果关系链。"

    def perform_full_analysis(
        self, weather_df: pd.DataFrame, traffic_df: pd.DataFrame
    ) -> Dict:
        """执行完整分析"""
        weather_aligned, traffic_aligned = self.align_time_series(
            weather_df, traffic_df
        )

        correlations = {}
        weather_vars = ["temperature", "humidity", "rainfall", "wind_speed"]
        traffic_vars = ["vehicle_count", "average_speed", "congestion_level"]

        correlation_matrix = []
        for w_var in weather_vars:
            row = []
            for t_var in traffic_vars:
                result = self.calculate_pearson_correlation(
                    weather_aligned[w_var],
                    traffic_aligned[t_var],
                    w_var,
                    t_var,
                )
                correlations[f"{w_var}_vs_{t_var}"] = {
                    "correlation": result.correlation,
                    "p_value": result.p_value,
                    "strength": result.strength,
                    "interpretation": result.interpretation,
                }
                row.append(result.correlation)
            correlation_matrix.append(row)

        lag_results = {}
        key_pairs = [
            ("rainfall", "vehicle_count"),
            ("rainfall", "congestion_level"),
            ("temperature", "vehicle_count"),
        ]

        for w_var, t_var in key_pairs:
            result = self.analyze_lag_relationship(
                weather_aligned[w_var],
                traffic_aligned[t_var],
                w_var,
                t_var,
                max_lag=6,
            )
            lag_results[f"{w_var}_leads_{t_var}"] = {
                "best_lag": result.best_lag,
                "correlation": result.correlation_at_best_lag,
                "interpretation": result.interpretation,
            }

        return {
            "correlations": correlations,
            "correlation_matrix": {
                "values": correlation_matrix,
                "weather_vars": weather_vars,
                "traffic_vars": traffic_vars,
            },
            "lag_analysis": lag_results,
            "data_points": len(weather_aligned),
            "time_range": {
                "start": str(weather_aligned["timestamp"].min()),
                "end": str(weather_aligned["timestamp"].max()),
            },
        }
