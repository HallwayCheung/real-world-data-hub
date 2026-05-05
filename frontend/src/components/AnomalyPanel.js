import React from 'react';

const AnomalyPanel = ({ anomalies }) => {
  if (!anomalies) return null;

  const { anomalies: anomalyList, summary } = anomalies;

  const getSeverityConfig = (severity) => {
    switch (severity) {
      case '严重':
        return { color: '#dc2626', bg: '#fef2f2', border: 'rgba(220, 38, 38, 0.15)' };
      case '中等':
        return { color: '#d97706', bg: '#fffbeb', border: 'rgba(217, 119, 6, 0.15)' };
      default:
        return { color: '#64748b', bg: '#f8fafc', border: 'rgba(100, 116, 139, 0.15)' };
    }
  };

  const getVariableIcon = (variable) => {
    const icons = {
      temperature: '🌡️',
      humidity: '💧',
      rainfall: '🌧️',
      wind_speed: '💨',
      vehicle_count: '🚗',
      average_speed: '⚡',
      congestion_level: '🚦',
    };
    return icons[variable] || '📊';
  };

  const hasAnomalies = summary?.total_count > 0;

  return (
    <div>
      <div style={{
        background: hasAnomalies ? '#fffbeb' : '#ecfdf5',
        border: `1px solid ${hasAnomalies ? 'rgba(217, 119, 6, 0.15)' : 'rgba(5, 150, 105, 0.15)'}`,
        borderRadius: '12px',
        padding: '1rem 1.25rem',
        marginBottom: '1rem',
      }}>
        <div style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          marginBottom: '0.5rem',
        }}>
          <span style={{ fontSize: '0.9375rem', fontWeight: '600', color: '#0f172a' }}>
            异常检测结果
          </span>
          <span style={{
            background: hasAnomalies ? 'rgba(217, 119, 6, 0.1)' : 'rgba(5, 150, 105, 0.1)',
            color: hasAnomalies ? '#d97706' : '#059669',
            padding: '0.25rem 0.75rem',
            borderRadius: '9999px',
            fontSize: '0.75rem',
            fontWeight: '600',
          }}>
            {hasAnomalies ? `${summary.total_count} 个异常` : '一切正常'}
          </span>
        </div>
        <p style={{
          fontSize: '0.8125rem',
          color: '#475569',
          lineHeight: '1.7',
        }}>
          {summary?.summary || '正在分析...'}
        </p>
      </div>

      <div style={{ maxHeight: '260px', overflowY: 'auto' }}>
        {anomalyList && anomalyList.length > 0 ? (
          anomalyList.slice(0, 5).map((anomaly, index) => {
            const config = getSeverityConfig(anomaly.severity);
            return (
              <div
                key={index}
                style={{
                  padding: '0.875rem 1rem',
                  background: config.bg,
                  border: `1px solid ${config.border}`,
                  borderRadius: '10px',
                  marginBottom: '0.5rem',
                }}
              >
                <div style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  marginBottom: '0.375rem',
                }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                    <span>{getVariableIcon(anomaly.variable)}</span>
                    <span style={{ fontSize: '0.8125rem', fontWeight: '600', color: '#0f172a' }}>
                      {anomaly.variable}
                    </span>
                  </div>
                  <span style={{
                    fontSize: '0.6875rem',
                    padding: '0.15rem 0.5rem',
                    borderRadius: '9999px',
                    background: config.bg,
                    color: config.color,
                    fontWeight: '600',
                    border: `1px solid ${config.border}`,
                  }}>
                    {anomaly.severity}
                  </span>
                </div>
                <p style={{
                  fontSize: '0.75rem',
                  color: '#475569',
                  lineHeight: '1.6',
                }}>
                  {anomaly.description}
                </p>
              </div>
            );
          })
        ) : (
          <div style={{
            textAlign: 'center',
            padding: '2rem',
            color: '#94a3b8',
          }}>
            <div style={{ fontSize: '2.5rem', marginBottom: '0.75rem' }}>✅</div>
            <p style={{ fontSize: '0.9375rem', fontWeight: '500', color: '#059669' }}>未检测到明显异常</p>
            <p style={{ fontSize: '0.8125rem', marginTop: '0.25rem' }}>所有指标均在正常范围内</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default AnomalyPanel;
