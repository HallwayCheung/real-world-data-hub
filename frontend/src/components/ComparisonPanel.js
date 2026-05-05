import React, { useState, useEffect } from 'react';
import ReactECharts from 'echarts-for-react';

const ComparisonPanel = () => {
  const [activeView, setActiveView] = useState('weekday-weekend');
  const [selectedSource, setSelectedSource] = useState('traffic');
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  const views = [
    { id: 'weekday-weekend', label: '工作日vs周末', icon: '📅' },
    { id: 'hourly-pattern', label: '时段模式', icon: '🕐' },
    { id: 'time-periods', label: '时段对比', icon: '📊' },
  ];

  const sources = [
    { id: 'traffic', label: '交通', icon: '🚗' },
    { id: 'weather', label: '天气', icon: '🌤️' },
    { id: 'air_quality', label: '空气质量', icon: '🌿' },
    { id: 'energy', label: '能源', icon: '⚡' },
  ];

  useEffect(() => {
    fetchData();
  }, [activeView, selectedSource]);

  const fetchData = async () => {
    setLoading(true);
    try {
      let url;
      switch (activeView) {
        case 'weekday-weekend':
          url = `http://localhost:8000/comparison/weekday-weekend?source=${selectedSource}&days=14`;
          break;
        case 'hourly-pattern':
          url = `http://localhost:8000/comparison/hourly-pattern?source=${selectedSource}&metric=vehicle_count&days=14`;
          break;
        case 'time-periods':
          url = `http://localhost:8000/comparison/time-periods?source=${selectedSource}&days=14`;
          break;
        default:
          url = `http://localhost:8000/comparison/weekday-weekend?source=${selectedSource}&days=14`;
      }

      const response = await fetch(url);
      const result = await response.json();
      setData(result);
    } catch (err) {
      console.error('Failed to fetch comparison data:', err);
    } finally {
      setLoading(false);
    }
  };

  const getWeekdayWeekendChartOption = () => {
    if (!data || !data.comparison) return {};

    const { weekday_avg, weekend_avg } = data.comparison;
    const metrics = Object.keys(weekday_avg || {});

    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
      },
      legend: {
        data: ['工作日', '周末'],
        bottom: 0,
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '15%',
        top: '10%',
        containLabel: true,
      },
      xAxis: {
        type: 'category',
        data: metrics.map(m => m.replace(/_/g, ' ')),
        axisLabel: {
          fontSize: 11,
          color: '#64748b',
          rotate: 15,
        },
      },
      yAxis: {
        type: 'value',
        axisLabel: {
          fontSize: 11,
          color: '#94a3b8',
        },
        splitLine: {
          lineStyle: { color: '#f1f5f9' },
        },
      },
      series: [
        {
          name: '工作日',
          type: 'bar',
          data: metrics.map(m => weekday_avg[m]?.toFixed(1) || 0),
          itemStyle: {
            color: '#4f46e5',
            borderRadius: [4, 4, 0, 0],
          },
          barWidth: '30%',
        },
        {
          name: '周末',
          type: 'bar',
          data: metrics.map(m => weekend_avg[m]?.toFixed(1) || 0),
          itemStyle: {
            color: '#7c3aed',
            borderRadius: [4, 4, 0, 0],
          },
          barWidth: '30%',
        },
      ],
    };
  };

  const getHourlyPatternChartOption = () => {
    if (!data || !data.pattern) return {};

    const { hours, values } = data.pattern;

    return {
      tooltip: {
        trigger: 'axis',
        formatter: '{b}:00 - 平均值: {c}',
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '3%',
        top: '10%',
        containLabel: true,
      },
      xAxis: {
        type: 'category',
        data: hours || Array.from({ length: 24 }, (_, i) => i),
        axisLabel: {
          fontSize: 11,
          color: '#64748b',
          formatter: '{value}:00',
        },
      },
      yAxis: {
        type: 'value',
        axisLabel: {
          fontSize: 11,
          color: '#94a3b8',
        },
        splitLine: {
          lineStyle: { color: '#f1f5f9' },
        },
      },
      series: [
        {
          type: 'line',
          data: values || [],
          smooth: true,
          symbol: 'circle',
          symbolSize: 6,
          lineStyle: {
            color: '#4f46e5',
            width: 3,
          },
          itemStyle: {
            color: '#4f46e5',
            borderColor: '#fff',
            borderWidth: 2,
          },
          areaStyle: {
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 0, y2: 1,
              colorStops: [
                { offset: 0, color: 'rgba(79, 70, 229, 0.3)' },
                { offset: 1, color: 'rgba(79, 70, 229, 0.02)' },
              ],
            },
          },
          markPoint: {
            data: [
              { type: 'max', name: '高峰', symbolSize: 50 },
              { type: 'min', name: '低谷', symbolSize: 50 },
            ],
            label: {
              fontSize: 10,
            },
          },
        },
      ],
    };
  };

  const getTimePeriodsChartOption = () => {
    if (!data || !data.comparison) return {};

    const { period1, period2 } = data.comparison;
    const metrics = Object.keys(period1?.avg || {});

    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
      },
      legend: {
        data: ['前期', '后期'],
        bottom: 0,
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '15%',
        top: '10%',
        containLabel: true,
      },
      xAxis: {
        type: 'category',
        data: metrics.map(m => m.replace(/_/g, ' ')),
        axisLabel: {
          fontSize: 11,
          color: '#64748b',
          rotate: 15,
        },
      },
      yAxis: {
        type: 'value',
        axisLabel: {
          fontSize: 11,
          color: '#94a3b8',
        },
        splitLine: {
          lineStyle: { color: '#f1f5f9' },
        },
      },
      series: [
        {
          name: '前期',
          type: 'bar',
          data: metrics.map(m => period1?.avg[m]?.toFixed(1) || 0),
          itemStyle: {
            color: '#06b6d4',
            borderRadius: [4, 4, 0, 0],
          },
          barWidth: '30%',
        },
        {
          name: '后期',
          type: 'bar',
          data: metrics.map(m => period2?.avg[m]?.toFixed(1) || 0),
          itemStyle: {
            color: '#f59e0b',
            borderRadius: [4, 4, 0, 0],
          },
          barWidth: '30%',
        },
      ],
    };
  };

  const getChartOption = () => {
    switch (activeView) {
      case 'weekday-weekend':
        return getWeekdayWeekendChartOption();
      case 'hourly-pattern':
        return getHourlyPatternChartOption();
      case 'time-periods':
        return getTimePeriodsChartOption();
      default:
        return {};
    }
  };

  const renderInsights = () => {
    if (!data) return null;

    let insights = [];

    if (activeView === 'weekday-weekend' && data.comparison) {
      const { weekday_avg, weekend_avg, difference_pct } = data.comparison;
      if (difference_pct) {
        Object.entries(difference_pct).forEach(([key, value]) => {
          if (Math.abs(value) > 10) {
            insights.push({
              type: value > 0 ? 'increase' : 'decrease',
              text: `${key.replace(/_/g, ' ')} 工作日比周末${value > 0 ? '高' : '低'} ${Math.abs(value).toFixed(1)}%`,
            });
          }
        });
      }
    }

    if (insights.length === 0) return null;

    return (
      <div style={{
        background: '#f8fafc',
        borderRadius: '10px',
        padding: '1rem',
        marginTop: '1rem',
      }}>
        <h4 style={{
          fontSize: '0.8125rem',
          fontWeight: '600',
          color: '#0f172a',
          marginBottom: '0.75rem',
          display: 'flex',
          alignItems: 'center',
          gap: '0.5rem',
        }}>
          <span>💡</span> 数据洞察
        </h4>
        <ul style={{ margin: 0, padding: 0, listStyle: 'none' }}>
          {insights.map((insight, index) => (
            <li key={index} style={{
              fontSize: '0.8125rem',
              color: '#475569',
              padding: '0.5rem 0',
              borderBottom: index < insights.length - 1 ? '1px solid #e2e8f0' : 'none',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
            }}>
              <span style={{
                color: insight.type === 'increase' ? '#16a34a' : '#dc2626',
                fontSize: '0.75rem',
              }}>
                {insight.type === 'increase' ? '↑' : '↓'}
              </span>
              {insight.text}
            </li>
          ))}
        </ul>
      </div>
    );
  };

  return (
    <div>
      {/* 视图选择 */}
      <div style={{
        display: 'flex',
        gap: '0.5rem',
        marginBottom: '1rem',
        flexWrap: 'wrap',
      }}>
        {views.map(view => (
          <button
            key={view.id}
            onClick={() => setActiveView(view.id)}
            style={{
              padding: '0.5rem 1rem',
              background: activeView === view.id ? '#4f46e5' : '#fff',
              color: activeView === view.id ? '#fff' : '#475569',
              border: `1px solid ${activeView === view.id ? '#4f46e5' : '#e2e8f0'}`,
              borderRadius: '8px',
              cursor: 'pointer',
              fontSize: '0.8125rem',
              fontWeight: '500',
              display: 'flex',
              alignItems: 'center',
              gap: '0.375rem',
              transition: 'all 0.2s',
            }}
          >
            <span>{view.icon}</span>
            {view.label}
          </button>
        ))}
      </div>

      {/* 数据源选择 */}
      <div style={{
        display: 'flex',
        gap: '0.5rem',
        marginBottom: '1.25rem',
      }}>
        {sources.map(source => (
          <button
            key={source.id}
            onClick={() => setSelectedSource(source.id)}
            style={{
              padding: '0.375rem 0.75rem',
              background: selectedSource === source.id ? '#eff6ff' : '#f8fafc',
              color: selectedSource === source.id ? '#2563eb' : '#64748b',
              border: `1px solid ${selectedSource === source.id ? '#bfdbfe' : '#e2e8f0'}`,
              borderRadius: '6px',
              cursor: 'pointer',
              fontSize: '0.75rem',
              fontWeight: '500',
              display: 'flex',
              alignItems: 'center',
              gap: '0.25rem',
            }}
          >
            <span>{source.icon}</span>
            {source.label}
          </button>
        ))}
      </div>

      {/* 图表 */}
      {loading ? (
        <div style={{
          display: 'flex',
          justifyContent: 'center',
          padding: '3rem',
          background: '#f8fafc',
          borderRadius: '12px',
        }}>
          <div className="loading-spinner" />
        </div>
      ) : (
        <div>
          <div style={{
            background: '#fff',
            borderRadius: '12px',
            padding: '1rem',
          }}>
            <ReactECharts
              option={getChartOption()}
              style={{ height: '350px' }}
              opts={{ renderer: 'svg' }}
            />
          </div>

          {renderInsights()}

          {/* 数据摘要 */}
          {data && data.comparison && (
            <div style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(3, 1fr)',
              gap: '0.75rem',
              marginTop: '1rem',
            }}>
              {activeView === 'weekday-weekend' && data.comparison.difference_pct && (
                <>
                  {Object.entries(data.comparison.difference_pct).slice(0, 3).map(([key, value]) => (
                    <div key={key} style={{
                      padding: '0.75rem',
                      background: '#f8fafc',
                      borderRadius: '8px',
                      textAlign: 'center',
                    }}>
                      <div style={{ fontSize: '0.6875rem', color: '#64748b', marginBottom: '0.25rem' }}>
                        {key.replace(/_/g, ' ')}
                      </div>
                      <div style={{
                        fontSize: '1rem',
                        fontWeight: '700',
                        fontFamily: "'JetBrains Mono', monospace",
                        color: value > 0 ? '#16a34a' : '#dc2626',
                      }}>
                        {value > 0 ? '+' : ''}{value.toFixed(1)}%
                      </div>
                    </div>
                  ))}
                </>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default ComparisonPanel;
