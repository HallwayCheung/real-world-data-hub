import React from 'react';

const InsightPanel = ({ insights, expanded = false }) => {
  if (!insights || insights.length === 0) {
    return (
      <div style={{
        textAlign: 'center',
        padding: '2.5rem',
        color: '#94a3b8',
      }}>
        <div style={{ fontSize: '2.5rem', marginBottom: '0.75rem' }}>💭</div>
        <p style={{ fontSize: '0.9375rem' }}>暂无洞察数据</p>
      </div>
    );
  }

  const getConfidenceConfig = (confidence) => {
    switch (confidence) {
      case '较高':
        return { className: 'high', label: '高置信度' };
      case '中等':
        return { className: 'medium', label: '中置信度' };
      default:
        return { className: 'low', label: '低置信度' };
    }
  };

  const getCategoryIcon = (category) => {
    const icons = {
      summary: '📋',
      weather_impact: '🌧️',
      temperature_effect: '🌡️',
      congestion_analysis: '🚗',
      temporal_pattern: '⏰',
    };
    return icons[category] || '💡';
  };

  const displayInsights = expanded ? insights : insights.slice(0, 4);

  return (
    <div style={{ maxHeight: expanded ? 'none' : '400px', overflowY: 'auto' }}>
      {displayInsights.map((insight, index) => {
        const confidence = getConfidenceConfig(insight.confidence);
        return (
          <div
            key={index}
            className="insight-card"
            style={{
              animationDelay: `${index * 0.1}s`,
              opacity: 0,
              animation: `fadeIn 0.5s ease-out ${index * 0.1}s forwards`,
            }}
          >
            <div className="insight-header">
              <div className="insight-title">
                <span style={{ fontSize: '1.125rem' }}>{getCategoryIcon(insight.category)}</span>
                <span>{insight.title}</span>
              </div>
              <span className={`insight-badge ${confidence.className}`}>
                {confidence.label}
              </span>
            </div>
            <div className="insight-content">
              {insight.content.split('。').filter(Boolean).map((sentence, i) => (
                <p key={i}>{sentence}。</p>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
};

export default InsightPanel;
