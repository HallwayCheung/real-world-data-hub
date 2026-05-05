import React, { useMemo } from 'react';
import ReactECharts from 'echarts-for-react';

const CorrelationHeatmap = ({ matrix, detailed = false }) => {
  const chartOption = useMemo(() => {
    if (!matrix || !matrix.values) return {};

    const { values, weather_vars, traffic_vars } = matrix;

    const data = [];
    for (let i = 0; i < weather_vars.length; i++) {
      for (let j = 0; j < traffic_vars.length; j++) {
        data.push([j, i, values[i][j]]);
      }
    }

    const varLabels = {
      temperature: '温度',
      humidity: '湿度',
      rainfall: '降雨',
      wind_speed: '风速',
      vehicle_count: '车流量',
      average_speed: '平均速度',
      congestion_level: '拥堵指数',
    };

    const xLabels = traffic_vars.map(v => varLabels[v] || v);
    const yLabels = weather_vars.map(v => varLabels[v] || v);

    return {
      tooltip: {
        position: 'top',
        backgroundColor: '#ffffff',
        borderColor: '#e2e8f0',
        textStyle: {
          color: '#0f172a',
          fontSize: 12,
        },
        shadowBlur: 10,
        shadowColor: 'rgba(0, 0, 0, 0.1)',
        formatter: (params) => {
          const [x, y, value] = params.data;
          const strength = Math.abs(value) > 0.6 ? '强' : Math.abs(value) > 0.4 ? '中' : '弱';
          const direction = value > 0 ? '正' : '负';
          return `<div style="font-weight:600;margin-bottom:6px;color:#4f46e5">${yLabels[y]} vs ${xLabels[x]}</div>
                  <div>相关系数: <span style="color:#4f46e5;font-weight:600">${value.toFixed(3)}</span></div>
                  <div>关联强度: ${strength}${direction}相关</div>`;
        },
      },
      grid: {
        left: '15%',
        right: '12%',
        bottom: '15%',
        top: '5%',
      },
      xAxis: {
        type: 'category',
        data: xLabels,
        axisLabel: {
          color: '#475569',
          rotate: 30,
          fontSize: 11,
          fontWeight: 500,
        },
        axisLine: { lineStyle: { color: '#e2e8f0' } },
        axisTick: { show: false },
      },
      yAxis: {
        type: 'category',
        data: yLabels,
        axisLabel: {
          color: '#475569',
          fontSize: 11,
          fontWeight: 500,
        },
        axisLine: { lineStyle: { color: '#e2e8f0' } },
        axisTick: { show: false },
      },
      visualMap: {
        min: -1,
        max: 1,
        calculable: true,
        orient: 'vertical',
        right: '0%',
        top: 'center',
        itemWidth: 12,
        itemHeight: detailed ? 120 : 100,
        inRange: {
          color: ['#ef4444', '#f97316', '#f1f5f9', '#3b82f6', '#4f46e5'],
        },
        textStyle: {
          color: '#94a3b8',
          fontSize: 10,
        },
      },
      series: [
        {
          name: '相关性',
          type: 'heatmap',
          data: data,
          label: {
            show: true,
            color: '#0f172a',
            fontSize: 12,
            fontWeight: 600,
            formatter: (params) => {
              return params.data[2].toFixed(2);
            },
          },
          emphasis: {
            itemStyle: {
              shadowBlur: 8,
              shadowColor: 'rgba(79, 70, 229, 0.2)',
              borderColor: '#4f46e5',
              borderWidth: 2,
            },
          },
          itemStyle: {
            borderColor: '#ffffff',
            borderWidth: 3,
            borderRadius: 6,
          },
        },
      ],
    };
  }, [matrix, detailed]);

  if (!matrix) {
    return (
      <div className="loading">
        <div className="loading-spinner" />
      </div>
    );
  }

  return (
    <ReactECharts
      option={chartOption}
      style={{ height: detailed ? '450px' : '350px', width: '100%' }}
      opts={{ renderer: 'canvas' }}
    />
  );
};

export default CorrelationHeatmap;
