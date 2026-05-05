import React, { useState, useEffect, useMemo } from 'react';
import ReactECharts from 'echarts-for-react';

const MultiSourceChart = ({ selectedSources = ['weather', 'traffic', 'air_quality'] }) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, [selectedSources]);

  const fetchData = async () => {
    setLoading(true);
    try {
      const results = await Promise.all(
        selectedSources.map(source =>
          fetch(`http://localhost:8000/datasources/${source}?days=3`).then(r => r.json())
        )
      );
      setData(results);
    } catch (err) {
      console.error('Failed to fetch data:', err);
    } finally {
      setLoading(false);
    }
  };

  const getChartOption = () => {
    if (!data || data.length === 0) return {};

    const sourceConfig = {
      weather: { keys: ['temperature', 'humidity'], colors: ['#f59e0b', '#3b82f6'] },
      traffic: { keys: ['vehicle_count', 'average_speed'], colors: ['#8b5cf6', '#10b981'] },
      air_quality: { keys: ['aqi', 'pm25'], colors: ['#ef4444', '#f97316'] },
      energy: { keys: ['electricity', 'carbon_emission'], colors: ['#6366f1', '#14b8a6'] },
      transit: { keys: ['metro_ridership', 'bus_ridership'], colors: ['#06b6d4', '#3b82f6'] },
      parking: { keys: ['occupancy_rate'], colors: ['#a855f7'] },
      events: { keys: ['total_attendance'], colors: ['#ec4899'] },
      social_media: { keys: ['post_count', 'sentiment_score'], colors: ['#14b8a6', '#f59e0b'] },
      economy: { keys: ['stock_index'], colors: ['#f97316'] },
      emergency: { keys: ['total_incidents'], colors: ['#ef4444'] },
      tourism: { keys: ['visitor_count'], colors: ['#a855f7'] },
    };

    const timestamps = data[0]?.data?.slice(0, 48).map(d => {
      const date = new Date(d.timestamp);
      return `${date.getMonth() + 1}/${date.getDate()} ${date.getHours()}:00`;
    }) || [];

    const series = [];
    const legends = [];
    let yAxisIndex = 0;

    data.forEach((sourceData, i) => {
      const sourceId = sourceData.source;
      const config = sourceConfig[sourceId] || { keys: [], colors: [] };

      config.keys.forEach((key, j) => {
        const values = sourceData.data?.slice(0, 48).map(d => d[key]) || [];
        const color = config.colors[j] || '#64748b';

        series.push({
          name: `${sourceId}_${key}`,
          type: 'line',
          yAxisIndex: yAxisIndex,
          data: values,
          smooth: true,
          symbol: 'none',
          lineStyle: {
            color: color,
            width: 2,
          },
          areaStyle: {
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 0, y2: 1,
              colorStops: [
                { offset: 0, color: `${color}15` },
                { offset: 1, color: `${color}05` },
              ],
            },
          },
        });

        legends.push(`${sourceId}_${key}`);
        yAxisIndex = Math.min(yAxisIndex + 1, 2);
      });
    });

    return {
      tooltip: {
        trigger: 'axis',
        backgroundColor: '#ffffff',
        borderColor: '#e2e8f0',
        textStyle: { color: '#0f172a' },
        shadowBlur: 10,
        shadowColor: 'rgba(0, 0, 0, 0.1)',
      },
      legend: {
        data: legends.slice(0, 6),
        textStyle: { color: '#475569', fontSize: 11 },
        top: 0,
        type: 'scroll',
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '8%',
        top: '12%',
        containLabel: true,
      },
      xAxis: {
        type: 'category',
        data: timestamps,
        axisLabel: { color: '#94a3b8', rotate: 45, fontSize: 10 },
        axisLine: { lineStyle: { color: '#e2e8f0' } },
        axisTick: { show: false },
      },
      yAxis: Array.from({ length: Math.min(yAxisIndex + 1, 3) }, (_, i) => ({
        type: 'value',
        position: i % 2 === 0 ? 'left' : 'right',
        axisLabel: { color: '#94a3b8', fontSize: 10 },
        axisLine: { show: false },
        splitLine: { lineStyle: { color: '#f1f5f9' } },
      })),
      series: series.slice(0, 6),
    };
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', padding: '3rem' }}>
        <div className="loading-spinner" />
      </div>
    );
  }

  return (
    <ReactECharts
      option={getChartOption()}
      style={{ height: '400px', width: '100%' }}
      opts={{ renderer: 'canvas' }}
    />
  );
};

export default MultiSourceChart;
