import React, { useState, useEffect } from 'react';
import ReactECharts from 'echarts-for-react';

const DataSourceOverview = () => {
  const [sources, setSources] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSources();
  }, []);

  const fetchSources = async () => {
    try {
      const response = await fetch('http://localhost:8000/datasources/summary?days=3');
      const data = await response.json();
      setSources(data.sources);
    } catch (err) {
      console.error('Failed to fetch sources:', err);
    } finally {
      setLoading(false);
    }
  };

  const sourceConfig = {
    weather: { icon: '🌤️', name: '天气数据', color: '#f59e0b', bg: '#fffbeb' },
    traffic: { icon: '🚗', name: '交通数据', color: '#3b82f6', bg: '#eff6ff' },
    air_quality: { icon: '🌿', name: '空气质量', color: '#10b981', bg: '#ecfdf5' },
    energy: { icon: '⚡', name: '能源消耗', color: '#8b5cf6', bg: '#f5f3ff' },
    transit: { icon: '🚇', name: '公共交通', color: '#06b6d4', bg: '#ecfeff' },
    parking: { icon: '🅿️', name: '停车数据', color: '#6366f1', bg: '#eef2ff' },
    events: { icon: '🎪', name: '活动事件', color: '#ec4899', bg: '#fdf2f8' },
    social_media: { icon: '📱', name: '社交媒体', color: '#14b8a6', bg: '#f0fdfa' },
    economy: { icon: '📈', name: '经济指标', color: '#f97316', bg: '#fff7ed' },
    emergency: { icon: '🚨', name: '应急服务', color: '#ef4444', bg: '#fef2f2' },
    tourism: { icon: '✈️', name: '旅游数据', color: '#a855f7', bg: '#faf5ff' },
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', padding: '3rem' }}>
        <div className="loading-spinner" />
      </div>
    );
  }

  if (!sources) return null;

  return (
    <div>
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
        gap: '1rem',
      }}>
        {Object.entries(sources).map(([key, source]) => {
          const config = sourceConfig[key] || { icon: '📊', name: key, color: '#64748b', bg: '#f8fafc' };
          const metrics = source.metrics || {};
          const firstMetric = Object.entries(metrics)[0];

          return (
            <div
              key={key}
              style={{
                background: '#ffffff',
                border: '1px solid #e2e8f0',
                borderRadius: '14px',
                padding: '1.25rem',
                transition: 'all 0.3s ease',
                cursor: 'default',
              }}
              onMouseEnter={(e) => {
                e.currentTarget.style.borderColor = config.color;
                e.currentTarget.style.boxShadow = `0 8px 24px ${config.color}15`;
                e.currentTarget.style.transform = 'translateY(-2px)';
              }}
              onMouseLeave={(e) => {
                e.currentTarget.style.borderColor = '#e2e8f0';
                e.currentTarget.style.boxShadow = 'none';
                e.currentTarget.style.transform = 'translateY(0)';
              }}
            >
              <div style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                marginBottom: '1rem',
              }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.625rem' }}>
                  <div style={{
                    width: '40px',
                    height: '40px',
                    borderRadius: '10px',
                    background: config.bg,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: '1.25rem',
                  }}>
                    {config.icon}
                  </div>
                  <div>
                    <div style={{ fontWeight: '600', fontSize: '0.9375rem', color: '#0f172a' }}>
                      {config.name}
                    </div>
                    <div style={{ fontSize: '0.75rem', color: '#94a3b8' }}>
                      {source.records} 条记录
                    </div>
                  </div>
                </div>
                <div style={{
                  padding: '0.25rem 0.625rem',
                  borderRadius: '9999px',
                  background: config.bg,
                  color: config.color,
                  fontSize: '0.6875rem',
                  fontWeight: '600',
                }}>
                  实时
                </div>
              </div>

              {firstMetric && (
                <div style={{
                  background: '#f8fafc',
                  borderRadius: '10px',
                  padding: '0.875rem',
                }}>
                  <div style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'baseline',
                  }}>
                    <span style={{ fontSize: '0.75rem', color: '#64748b', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                      {firstMetric[0]}
                    </span>
                    <span style={{
                      fontSize: '1.5rem',
                      fontWeight: '700',
                      color: config.color,
                      fontFamily: "'JetBrains Mono', monospace",
                    }}>
                      {firstMetric[1].mean}
                    </span>
                  </div>
                  <div style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    marginTop: '0.5rem',
                    fontSize: '0.6875rem',
                    color: '#94a3b8',
                  }}>
                    <span>最小: {firstMetric[1].min}</span>
                    <span>最大: {firstMetric[1].max}</span>
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default DataSourceOverview;
