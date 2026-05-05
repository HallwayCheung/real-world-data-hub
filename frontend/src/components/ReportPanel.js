import React from 'react';

const ReportPanel = ({ report }) => {
  if (!report) return null;

  const { weather_summary, traffic_summary, key_findings, recommendations } = report;

  const sections = [
    {
      title: '天气概况',
      icon: '🌤️',
      bg: '#fffbeb',
      border: 'rgba(217, 119, 6, 0.12)',
      items: [
        { label: '平均温度', value: `${weather_summary?.temperature?.average}°C` },
        { label: '温度范围', value: `${weather_summary?.temperature?.min}°C ~ ${weather_summary?.temperature?.max}°C` },
        { label: '总降雨量', value: `${weather_summary?.rainfall?.total}mm` },
        { label: '主要天气', value: weather_summary?.dominant_condition },
      ],
    },
    {
      title: '交通概况',
      icon: '🚗',
      bg: '#f5f3ff',
      border: 'rgba(124, 58, 237, 0.12)',
      items: [
        { label: '平均车流量', value: `${traffic_summary?.vehicle_count?.average} 辆/小时` },
        { label: '平均速度', value: `${traffic_summary?.speed?.average} km/h` },
        { label: '高峰时段', value: `${traffic_summary?.peak_hour}:00` },
        { label: '拥堵时段', value: `${traffic_summary?.congestion?.congested_hours} 小时` },
      ],
    },
  ];

  return (
    <div>
      <div className="grid grid-2" style={{ marginBottom: '2rem' }}>
        {sections.map((section, index) => (
          <div
            key={index}
            style={{
              background: section.bg,
              border: `1px solid ${section.border}`,
              borderRadius: '14px',
              padding: '1.5rem',
            }}
          >
            <div style={{
              display: 'flex',
              alignItems: 'center',
              gap: '0.75rem',
              marginBottom: '1.25rem',
            }}>
              <span style={{ fontSize: '1.375rem' }}>{section.icon}</span>
              <span style={{ fontWeight: '700', color: '#0f172a', fontSize: '1rem' }}>{section.title}</span>
            </div>
            <div style={{ display: 'grid', gap: '0.875rem' }}>
              {section.items.map((item, i) => (
                <div
                  key={i}
                  style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    padding: '0.5rem 0',
                    borderBottom: i < section.items.length - 1 ? '1px solid rgba(0, 0, 0, 0.05)' : 'none',
                  }}
                >
                  <span style={{ fontSize: '0.875rem', color: '#475569' }}>{item.label}</span>
                  <span style={{ fontSize: '0.9375rem', fontWeight: '600', color: '#0f172a' }}>{item.value}</span>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>

      <div style={{ marginBottom: '2rem' }}>
        <h3 style={{
          fontSize: '1rem',
          fontWeight: '700',
          color: '#0f172a',
          marginBottom: '1.25rem',
          display: 'flex',
          alignItems: 'center',
          gap: '0.625rem',
        }}>
          <span>🔍</span> 关键发现
        </h3>
        <div style={{ display: 'grid', gap: '0.75rem' }}>
          {key_findings?.map((finding, index) => (
            <div
              key={index}
              style={{
                display: 'flex',
                gap: '1rem',
                padding: '1rem 1.25rem',
                background: '#f8fafc',
                border: '1px solid #e2e8f0',
                borderRadius: '12px',
              }}
            >
              <span style={{
                minWidth: '28px',
                height: '28px',
                borderRadius: '50%',
                background: 'linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '0.8125rem',
                fontWeight: '700',
                color: 'white',
              }}>
                {index + 1}
              </span>
              <p style={{
                fontSize: '0.9375rem',
                color: '#475569',
                lineHeight: '1.7',
              }}>
                {finding}
              </p>
            </div>
          ))}
        </div>
      </div>

      <div>
        <h3 style={{
          fontSize: '1rem',
          fontWeight: '700',
          color: '#0f172a',
          marginBottom: '1.25rem',
          display: 'flex',
          alignItems: 'center',
          gap: '0.625rem',
        }}>
          <span>💡</span> 优化建议
        </h3>
        <div style={{
          background: '#ecfdf5',
          border: '1px solid rgba(5, 150, 105, 0.12)',
          borderRadius: '14px',
          padding: '1.5rem',
        }}>
          <div style={{ display: 'grid', gap: '0.875rem' }}>
            {recommendations?.map((rec, index) => (
              <div
                key={index}
                style={{
                  display: 'flex',
                  alignItems: 'flex-start',
                  gap: '0.75rem',
                }}
              >
                <span style={{
                  color: '#059669',
                  fontSize: '1.25rem',
                  marginTop: '1px',
                  lineHeight: 1,
                }}>•</span>
                <p style={{
                  fontSize: '0.9375rem',
                  color: '#475569',
                  lineHeight: '1.7',
                }}>
                  {rec}
                </p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ReportPanel;
