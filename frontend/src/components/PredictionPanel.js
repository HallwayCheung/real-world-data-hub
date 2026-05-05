import React, { useState } from 'react';
import ReactECharts from 'echarts-for-react';
import { predictionApi } from '../services/api';

const PredictionPanel = () => {
  const [temperature, setTemperature] = useState(20);
  const [rainfall, setRainfall] = useState(0);
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePredict = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await predictionApi.predictTraffic({
        temperature,
        rainfall,
        humidity: 60,
        wind_speed: 10,
      });
      setPrediction(response.data);
    } catch (err) {
      setError('预测失败，请重试');
      console.error('Prediction error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getImportanceChart = () => {
    if (!prediction?.feature_importance) return null;

    const features = Object.entries(prediction.feature_importance)
      .sort((a, b) => b[1] - a[1]);

    const featureLabels = {
      temperature: '温度',
      humidity: '湿度',
      rainfall: '降雨',
      wind_speed: '风速',
      hour: '时段',
      day_of_week: '星期',
      is_rush_hour: '高峰时段',
      is_weekday: '工作日',
    };

    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: '#ffffff',
        borderColor: '#e2e8f0',
        textStyle: { color: '#0f172a' },
        shadowBlur: 10,
        shadowColor: 'rgba(0, 0, 0, 0.1)',
      },
      grid: {
        left: '3%',
        right: '8%',
        bottom: '3%',
        top: '3%',
        containLabel: true,
      },
      xAxis: {
        type: 'value',
        axisLabel: {
          color: '#94a3b8',
          formatter: '{value}%',
          fontFamily: 'JetBrains Mono',
        },
        axisLine: { lineStyle: { color: '#e2e8f0' } },
        splitLine: { lineStyle: { color: '#f1f5f9' } },
      },
      yAxis: {
        type: 'category',
        data: features.map(([key]) => featureLabels[key] || key),
        axisLabel: { color: '#475569', fontWeight: 500 },
        axisLine: { lineStyle: { color: '#e2e8f0' } },
      },
      series: [
        {
          type: 'bar',
          data: features.map(([, value]) => (value * 100).toFixed(1)),
          itemStyle: {
            borderRadius: [0, 6, 6, 0],
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 1, y2: 0,
              colorStops: [
                { offset: 0, color: '#4f46e5' },
                { offset: 1, color: '#7c3aed' },
              ],
            },
          },
          label: {
            show: true,
            position: 'right',
            color: '#64748b',
            fontSize: 11,
            fontWeight: 600,
            fontFamily: 'JetBrains Mono',
            formatter: '{c}%',
          },
        },
      ],
    };
  };

  return (
    <div>
      <div className="grid grid-2" style={{ marginBottom: '1.5rem' }}>
        <div className="form-group">
          <label className="form-label">温度 (°C)</label>
          <input
            type="number"
            value={temperature}
            onChange={(e) => setTemperature(Number(e.target.value))}
            min="-20"
            max="45"
            className="form-input"
            placeholder="输入温度"
          />
        </div>
        <div className="form-group">
          <label className="form-label">降雨量 (mm)</label>
          <input
            type="number"
            value={rainfall}
            onChange={(e) => setRainfall(Number(e.target.value))}
            min="0"
            max="100"
            className="form-input"
            placeholder="输入降雨量"
          />
        </div>
      </div>

      <button
        onClick={handlePredict}
        className="btn btn-primary btn-block"
        disabled={loading}
        style={{ marginBottom: '2rem' }}
      >
        {loading ? (
          <>
            <div className="loading-spinner" style={{ width: '16px', height: '16px', borderWidth: '2px' }} />
            预测中...
          </>
        ) : (
          <>
            <span>🔮</span>
            开始预测
          </>
        )}
      </button>

      {error && (
        <div className="error-message" style={{ marginBottom: '1.5rem' }}>
          <span>⚠️</span>
          {error}
        </div>
      )}

      {prediction && (
        <div className="slide-up">
          <div className="prediction-result">
            <div style={{
              fontSize: '0.8125rem',
              color: '#64748b',
              marginBottom: '0.5rem',
              fontWeight: '600',
              letterSpacing: '0.05em',
              textTransform: 'uppercase',
            }}>
              预测车流量
            </div>
            <div className="prediction-value">
              {prediction.prediction.vehicle_count}
            </div>
            <div className="prediction-unit">辆/小时</div>
            <div className="prediction-range">
              置信区间: {prediction.prediction.confidence_interval.lower} - {prediction.prediction.confidence_interval.upper}
            </div>
          </div>

          <div style={{
            background: '#f8fafc',
            border: '1px solid #e2e8f0',
            borderRadius: '12px',
            padding: '1.25rem',
            marginBottom: '1.5rem',
          }}>
            <div style={{
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
              marginBottom: '0.75rem',
            }}>
              <span style={{ fontSize: '1.125rem' }}>💡</span>
              <span style={{ fontWeight: '600', fontSize: '0.9375rem', color: '#0f172a' }}>
                预测分析
              </span>
            </div>
            <p style={{
              fontSize: '0.875rem',
              color: '#475569',
              lineHeight: '1.8',
            }}>
              {prediction.insight}
            </p>
          </div>

          {prediction.feature_importance && (
            <div>
              <div style={{
                fontSize: '0.9375rem',
                fontWeight: '600',
                color: '#0f172a',
                marginBottom: '1rem',
                display: 'flex',
                alignItems: 'center',
                gap: '0.5rem',
              }}>
                <span>📊</span> 影响因素分析
              </div>
              <ReactECharts
                option={getImportanceChart()}
                style={{ height: '200px', width: '100%' }}
                opts={{ renderer: 'canvas' }}
              />
            </div>
          )}

          <p style={{
            fontSize: '0.75rem',
            color: '#94a3b8',
            marginTop: '1.5rem',
            fontStyle: 'italic',
            textAlign: 'center',
          }}>
            {prediction.disclaimer}
          </p>
        </div>
      )}
    </div>
  );
};

export default PredictionPanel;
