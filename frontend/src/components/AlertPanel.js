import React, { useState, useEffect } from 'react';

const AlertPanel = () => {
  const [alerts, setAlerts] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAlerts();
  }, []);

  const fetchAlerts = async () => {
    try {
      const response = await fetch('http://localhost:8000/alerts?days=3');
      const data = await response.json();
      setAlerts(data);
    } catch (err) {
      console.error('Failed to fetch alerts:', err);
    } finally {
      setLoading(false);
    }
  };

  const getLevelConfig = (level) => {
    switch (level) {
      case 'critical':
        return { color: '#dc2626', bg: '#fef2f2', icon: '🚨', label: '严重' };
      case 'warning':
        return { color: '#d97706', bg: '#fffbeb', icon: '⚠️', label: '警告' };
      default:
        return { color: '#2563eb', bg: '#eff6ff', icon: 'ℹ️', label: '信息' };
    }
  };

  const getSourceIcon = (source) => {
    const icons = {
      weather: '🌤️',
      traffic: '🚗',
      air_quality: '🌿',
      energy: '⚡',
      emergency: '🚨',
    };
    return icons[source] || '📊';
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}>
        <div className="loading-spinner" />
      </div>
    );
  }

  if (!alerts) return null;

  const { summary, alerts: alertList } = alerts;

  return (
    <div>
      {/* 摘要卡片 */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(4, 1fr)',
        gap: '0.75rem',
        marginBottom: '1.25rem',
      }}>
        <div style={{
          background: '#f8fafc',
          borderRadius: '10px',
          padding: '1rem',
          textAlign: 'center',
        }}>
          <div style={{ fontSize: '1.75rem', fontWeight: '700', color: '#0f172a', fontFamily: "'JetBrains Mono', monospace" }}>
            {summary.total}
          </div>
          <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '0.25rem' }}>总告警</div>
        </div>
        <div style={{
          background: '#fef2f2',
          borderRadius: '10px',
          padding: '1rem',
          textAlign: 'center',
        }}>
          <div style={{ fontSize: '1.75rem', fontWeight: '700', color: '#dc2626', fontFamily: "'JetBrains Mono', monospace" }}>
            {summary.critical}
          </div>
          <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '0.25rem' }}>严重</div>
        </div>
        <div style={{
          background: '#fffbeb',
          borderRadius: '10px',
          padding: '1rem',
          textAlign: 'center',
        }}>
          <div style={{ fontSize: '1.75rem', fontWeight: '700', color: '#d97706', fontFamily: "'JetBrains Mono', monospace" }}>
            {summary.warning}
          </div>
          <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '0.25rem' }}>警告</div>
        </div>
        <div style={{
          background: '#eff6ff',
          borderRadius: '10px',
          padding: '1rem',
          textAlign: 'center',
        }}>
          <div style={{ fontSize: '1.75rem', fontWeight: '700', color: '#2563eb', fontFamily: "'JetBrains Mono', monospace" }}>
            {summary.info}
          </div>
          <div style={{ fontSize: '0.75rem', color: '#64748b', marginTop: '0.25rem' }}>信息</div>
        </div>
      </div>

      {/* 告警状态 */}
      <div style={{
        background: summary.total === 0 ? '#ecfdf5' : '#fffbeb',
        border: `1px solid ${summary.total === 0 ? 'rgba(5, 150, 105, 0.15)' : 'rgba(217, 119, 6, 0.15)'}`,
        borderRadius: '12px',
        padding: '1rem 1.25rem',
        marginBottom: '1.25rem',
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <span style={{ fontSize: '1.25rem' }}>{summary.total === 0 ? '✅' : '⚠️'}</span>
          <span style={{ fontWeight: '600', color: '#0f172a' }}>{summary.summary}</span>
        </div>
      </div>

      {/* 告警列表 */}
      {alertList && alertList.length > 0 && (
        <div style={{ maxHeight: '300px', overflowY: 'auto' }}>
          {alertList.map((alert, index) => {
            const config = getLevelConfig(alert.level);
            return (
              <div
                key={index}
                style={{
                  padding: '1rem',
                  background: config.bg,
                  border: `1px solid ${config.color}20`,
                  borderRadius: '10px',
                  marginBottom: '0.75rem',
                }}
              >
                <div style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  marginBottom: '0.5rem',
                }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <span>{getSourceIcon(alert.source)}</span>
                    <span style={{ fontWeight: '600', color: '#0f172a' }}>{alert.title}</span>
                  </div>
                  <span style={{
                    padding: '0.2rem 0.5rem',
                    borderRadius: '9999px',
                    background: `${config.color}15`,
                    color: config.color,
                    fontSize: '0.6875rem',
                    fontWeight: '600',
                  }}>
                    {config.label}
                  </span>
                </div>
                <p style={{ fontSize: '0.8125rem', color: '#475569' }}>{alert.message}</p>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

export default AlertPanel;
