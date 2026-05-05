import React, { useState, useEffect, useCallback } from 'react';
import { weatherApi, trafficApi, analysisApi } from '../services/api';
import WeatherTrafficChart from './WeatherTrafficChart';
import CorrelationHeatmap from './CorrelationHeatmap';
import InsightPanel from './InsightPanel';
import PredictionPanel from './PredictionPanel';
import CurrentStatus from './CurrentStatus';
import AnomalyPanel from './AnomalyPanel';
import ReportPanel from './ReportPanel';
import DataSourceOverview from './DataSourceOverview';
import MultiSourceChart from './MultiSourceChart';
import AlertPanel from './AlertPanel';
import ScenarioPanel from './ScenarioPanel';
import ComparisonPanel from './ComparisonPanel';

const Dashboard = () => {
  const [weatherData, setWeatherData] = useState(null);
  const [trafficData, setTrafficData] = useState(null);
  const [correlationData, setCorrelationData] = useState(null);
  const [insights, setInsights] = useState(null);
  const [currentWeather, setCurrentWeather] = useState(null);
  const [currentTraffic, setCurrentTraffic] = useState(null);
  const [anomalies, setAnomalies] = useState(null);
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [days, setDays] = useState(7);
  const [activeTab, setActiveTab] = useState('overview');

  const fetchData = useCallback(async () => {
    setLoading(true);
    setError(null);

    try {
      const [
        weatherRes,
        trafficRes,
        correlationRes,
        insightRes,
        currentWeatherRes,
        currentTrafficRes,
        anomalyRes,
        reportRes,
      ] = await Promise.all([
        weatherApi.getWeather(days),
        trafficApi.getTraffic(days),
        analysisApi.getCorrelation(30),
        analysisApi.getInsight(30),
        weatherApi.getCurrentWeather(),
        trafficApi.getCurrentTraffic(),
        fetch(`http://localhost:8000/anomaly?days=${days}`).then(r => r.json()),
        fetch(`http://localhost:8000/report?days=${days}`).then(r => r.json()),
      ]);

      setWeatherData(weatherRes.data);
      setTrafficData(trafficRes.data);
      setCorrelationData(correlationRes.data);
      setInsights(insightRes.data);
      setCurrentWeather(currentWeatherRes.data);
      setCurrentTraffic(currentTrafficRes.data);
      setAnomalies(anomalyRes);
      setReport(reportRes);
    } catch (err) {
      console.error('数据加载失败:', err);
      setError('数据加载失败，请确保后端服务已启动');
    } finally {
      setLoading(false);
    }
  }, [days]);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  const tabs = [
    { id: 'overview', label: '数据概览', icon: '📊' },
    { id: 'sources', label: '数据源', icon: '🔗' },
    { id: 'analysis', label: '深度分析', icon: '🔬' },
    { id: 'predict', label: '预测中心', icon: '🔮' },
    { id: 'alerts', label: '告警监控', icon: '🚨' },
    { id: 'scenarios', label: '场景分析', icon: '🎯' },
    { id: 'comparison', label: '数据对比', icon: '⚖️' },
    { id: 'report', label: '分析报告', icon: '📋' },
  ];

  const features = [
    '11种数据源',
    '实时监控',
    '相关性分析',
    '异常检测',
    'AI洞察',
    '趋势预测',
    '告警监控',
    '场景模拟',
    '数据对比',
    '数据导出',
  ];

  if (loading) {
    return (
      <div className="loading">
        <div className="loading-spinner" />
        <span className="loading-text">正在加载数据...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-message">
        <span>⚠️</span>
        <span>{error}</span>
        <button onClick={fetchData} className="btn btn-secondary" style={{ marginLeft: 'auto' }}>
          重试
        </button>
      </div>
    );
  }

  return (
    <div className="dashboard fade-in">
      {/* 英雄区域 */}
      <section className="hero-section">
        <div className="hero-badge">
          <span>✨</span>
          <span>11种数据源 · 智能分析</span>
        </div>
        <h1 className="hero-title">
          洞察数据背后的故事
        </h1>
        <p className="hero-subtitle">
          聚合天气、交通、空气质量、能源、公共交通等11种数据源，
          通过智能分析引擎揭示数据间的关联与趋势。
          支持异常告警、场景模拟、数据对比等实用功能，为您的决策提供数据驱动的洞察支持
        </p>
        <div className="hero-stats">
          <div className="hero-stat">
            <div className="hero-stat-value">11</div>
            <div className="hero-stat-label">数据源接入</div>
          </div>
          <div className="hero-stat">
            <div className="hero-stat-value">50+</div>
            <div className="hero-stat-label">分析指标</div>
          </div>
          <div className="hero-stat">
            <div className="hero-stat-value">AI</div>
            <div className="hero-stat-label">智能洞察</div>
          </div>
          <div className="hero-stat">
            <div className="hero-stat-value">24/7</div>
            <div className="hero-stat-label">实时监控</div>
          </div>
        </div>
        <div className="feature-tags">
          {features.map((feature, index) => (
            <span key={index} className="feature-tag">{feature}</span>
          ))}
        </div>
      </section>

      {/* 控制栏 */}
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: '1.5rem',
      }}>
        <div className="nav-tabs">
          {tabs.map(tab => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`nav-tab ${activeTab === tab.id ? 'active' : ''}`}
            >
              <span>{tab.icon}</span>
              <span>{tab.label}</span>
            </button>
          ))}
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
          <select
            value={days}
            onChange={(e) => setDays(Number(e.target.value))}
            className="form-select"
            style={{ width: 'auto', minWidth: '120px' }}
          >
            <option value={7}>近 7 天</option>
            <option value={14}>近 14 天</option>
            <option value={30}>近 30 天</option>
          </select>
          <button onClick={fetchData} className="btn btn-secondary">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M23 4v6h-6M1 20v-6h6" />
              <path d="M3.51 9a9 9 0 0114.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0020.49 15" />
            </svg>
            刷新
          </button>
        </div>
      </div>

      {/* 实时状态 */}
      <CurrentStatus weather={currentWeather} traffic={currentTraffic} />

      {/* 主内容区域 */}
      {activeTab === 'overview' && (
        <div className="slide-up">
          <div className="grid grid-2" style={{ marginBottom: '1.5rem' }}>
            <div className="card">
              <div className="card-header">
                <div className="card-title">
                  <span className="icon">📈</span>
                  天气与交通趋势
                </div>
                <span className="card-badge">实时数据</span>
              </div>
              <div className="chart-container">
                {weatherData && trafficData && (
                  <WeatherTrafficChart
                    weatherData={weatherData.data}
                    trafficData={trafficData.data}
                  />
                )}
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <div className="card-title">
                  <span className="icon">🔥</span>
                  相关性分析
                </div>
                <span className="card-badge">Pearson</span>
              </div>
              <div className="chart-container">
                {correlationData && (
                  <CorrelationHeatmap
                    matrix={correlationData.correlation_matrix}
                  />
                )}
              </div>
            </div>
          </div>

          <div className="grid grid-2" style={{ marginBottom: '1.5rem' }}>
            <div className="card">
              <div className="card-header">
                <div className="card-title">
                  <span className="icon">💡</span>
                  AI 数据洞察
                </div>
                <span className="card-badge">智能分析</span>
              </div>
              {insights && <InsightPanel insights={insights.insights} />}
            </div>

            <div className="card">
              <div className="card-header">
                <div className="card-title">
                  <span className="icon">⚠️</span>
                  异常监控
                </div>
                <span className="card-badge">检测</span>
              </div>
              {anomalies && <AnomalyPanel anomalies={anomalies} />}
            </div>
          </div>

          {/* 多源数据对比 */}
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">📊</span>
                多源数据对比
              </div>
              <span className="card-badge">综合视图</span>
            </div>
            <MultiSourceChart selectedSources={['weather', 'traffic', 'air_quality']} />
          </div>
        </div>
      )}

      {activeTab === 'sources' && (
        <div className="slide-up">
          <div className="card" style={{ marginBottom: '1.5rem' }}>
            <div className="card-header">
              <div className="card-title">
                <span className="icon">🔗</span>
                数据源总览
              </div>
              <span className="card-badge">11种数据源</span>
            </div>
            <DataSourceOverview />
          </div>
        </div>
      )}

      {activeTab === 'analysis' && (
        <div className="slide-up">
          <div className="card" style={{ marginBottom: '1.5rem' }}>
            <div className="card-header">
              <div className="card-title">
                <span className="icon">📊</span>
                深度相关性分析
              </div>
              <span className="card-badge">详细视图</span>
            </div>
            <div className="chart-container" style={{ minHeight: '450px' }}>
              {correlationData && (
                <CorrelationHeatmap
                  matrix={correlationData.correlation_matrix}
                  detailed={true}
                />
              )}
            </div>
          </div>

          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">🧠</span>
                完整分析报告
              </div>
            </div>
            {insights && <InsightPanel insights={insights.insights} expanded={true} />}
          </div>
        </div>
      )}

      {activeTab === 'predict' && (
        <div className="slide-up">
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">🔮</span>
                交通流量预测
              </div>
              <span className="card-badge">机器学习</span>
            </div>
            <PredictionPanel />
          </div>
        </div>
      )}

      {activeTab === 'report' && (
        <div className="slide-up">
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">📋</span>
                数据分析报告
              </div>
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                <a
                  href="http://localhost:8000/export/weather/csv"
                  className="btn btn-ghost"
                  style={{ fontSize: '0.8125rem', textDecoration: 'none' }}
                >
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                    <polyline points="7 10 12 15 17 10" />
                    <line x1="12" y1="15" x2="12" y2="3" />
                  </svg>
                  导出天气
                </a>
                <a
                  href="http://localhost:8000/export/traffic/csv"
                  className="btn btn-ghost"
                  style={{ fontSize: '0.8125rem', textDecoration: 'none' }}
                >
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                    <polyline points="7 10 12 15 17 10" />
                    <line x1="12" y1="15" x2="12" y2="3" />
                  </svg>
                  导出交通
                </a>
              </div>
            </div>
            {report && <ReportPanel report={report} />}
          </div>
        </div>
      )}

      {activeTab === 'alerts' && (
        <div className="slide-up">
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">🚨</span>
                告警监控中心
              </div>
              <span className="card-badge">实时监控</span>
            </div>
            <AlertPanel />
          </div>
        </div>
      )}

      {activeTab === 'scenarios' && (
        <div className="slide-up">
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">🎯</span>
                场景分析模拟
              </div>
              <span className="card-badge">What-If</span>
            </div>
            <ScenarioPanel />
          </div>
        </div>
      )}

      {activeTab === 'comparison' && (
        <div className="slide-up">
          <div className="card">
            <div className="card-header">
              <div className="card-title">
                <span className="icon">⚖️</span>
                数据对比分析
              </div>
              <span className="card-badge">多维度</span>
            </div>
            <ComparisonPanel />
          </div>
        </div>
      )}

      {/* 底部 */}
      <footer style={{
        textAlign: 'center',
        padding: '3rem 0 2rem',
        marginTop: '3rem',
        borderTop: '1px solid #e2e8f0',
      }}>
        <p style={{ color: '#94a3b8', fontSize: '0.8125rem', fontWeight: '500' }}>
          Real-world Data Hub © {new Date().getFullYear()} · 11种数据源 · 智能分析
        </p>
      </footer>
    </div>
  );
};

export default Dashboard;
