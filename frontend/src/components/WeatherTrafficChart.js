import React, { useMemo } from 'react';
import ReactECharts from 'echarts-for-react';

const WeatherTrafficChart = ({ weatherData, trafficData }) => {
  const chartOption = useMemo(() => {
    if (!weatherData || !trafficData || weatherData.length === 0) {
      return {};
    }

    const timestamps = weatherData.map(d => {
      const date = new Date(d.timestamp);
      return `${date.getMonth() + 1}/${date.getDate()} ${date.getHours()}:00`;
    });

    const temperatures = weatherData.map(d => d.temperature);
    const rainfalls = weatherData.map(d => d.rainfall);
    const vehicleCounts = trafficData.map(d => d.vehicle_count);
    const avgSpeeds = trafficData.map(d => d.average_speed);

    return {
      tooltip: {
        trigger: 'axis',
        axisPointer: {
          type: 'cross',
          crossStyle: {
            color: '#94a3b8',
          },
        },
        backgroundColor: '#ffffff',
        borderColor: '#e2e8f0',
        textStyle: {
          color: '#0f172a',
          fontSize: 12,
        },
        shadowBlur: 10,
        shadowColor: 'rgba(0, 0, 0, 0.1)',
        formatter: function (params) {
          let result = `<div style="font-weight:600;margin-bottom:8px;color:#4f46e5">${params[0].axisValue}</div>`;
          params.forEach(param => {
            const color = param.color;
            const marker = `<span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${color};margin-right:8px"></span>`;
            result += `<div style="display:flex;justify-content:space-between;align-items:center;min-width:150px;padding:2px 0">
              <span>${marker}${param.seriesName}</span>
              <span style="font-weight:600;margin-left:16px">${param.value}</span>
            </div>`;
          });
          return result;
        },
      },
      legend: {
        data: ['温度', '降雨量', '车流量', '平均速度'],
        textStyle: {
          color: '#475569',
          fontSize: 12,
        },
        top: 0,
        itemGap: 20,
        itemWidth: 16,
        itemHeight: 8,
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '8%',
        top: '15%',
        containLabel: true,
      },
      xAxis: {
        type: 'category',
        data: timestamps,
        axisLabel: {
          color: '#94a3b8',
          rotate: 45,
          fontSize: 10,
        },
        axisLine: {
          lineStyle: {
            color: '#e2e8f0',
          },
        },
        axisTick: { show: false },
      },
      yAxis: [
        {
          type: 'value',
          name: '温度(°C) / 降雨(mm)',
          position: 'left',
          nameTextStyle: {
            color: '#94a3b8',
            fontSize: 11,
          },
          axisLabel: {
            color: '#94a3b8',
            fontSize: 11,
          },
          axisLine: { show: false },
          splitLine: {
            lineStyle: {
              color: '#f1f5f9',
            },
          },
        },
        {
          type: 'value',
          name: '车流量 / 速度(km/h)',
          position: 'right',
          nameTextStyle: {
            color: '#94a3b8',
            fontSize: 11,
          },
          axisLabel: {
            color: '#94a3b8',
            fontSize: 11,
          },
          axisLine: { show: false },
          splitLine: { show: false },
        },
      ],
      series: [
        {
          name: '温度',
          type: 'line',
          data: temperatures,
          smooth: true,
          symbol: 'none',
          lineStyle: {
            color: '#f59e0b',
            width: 2,
          },
          areaStyle: {
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 0, y2: 1,
              colorStops: [
                { offset: 0, color: 'rgba(245, 158, 11, 0.15)' },
                { offset: 1, color: 'rgba(245, 158, 11, 0)' },
              ],
            },
          },
        },
        {
          name: '降雨量',
          type: 'bar',
          data: rainfalls,
          barWidth: '30%',
          itemStyle: {
            color: {
              type: 'linear',
              x: 0, y: 0, x2: 0, y2: 1,
              colorStops: [
                { offset: 0, color: '#3b82f6' },
                { offset: 1, color: '#2563eb' },
              ],
            },
            borderRadius: [4, 4, 0, 0],
          },
        },
        {
          name: '车流量',
          type: 'line',
          yAxisIndex: 1,
          data: vehicleCounts,
          smooth: true,
          symbol: 'none',
          lineStyle: {
            color: '#7c3aed',
            width: 2,
          },
        },
        {
          name: '平均速度',
          type: 'line',
          yAxisIndex: 1,
          data: avgSpeeds,
          smooth: true,
          symbol: 'none',
          lineStyle: {
            color: '#10b981',
            width: 2,
            type: 'dashed',
          },
        },
      ],
    };
  }, [weatherData, trafficData]);

  if (!weatherData || !trafficData) {
    return (
      <div className="loading">
        <div className="loading-spinner" />
      </div>
    );
  }

  return (
    <ReactECharts
      option={chartOption}
      style={{ height: '350px', width: '100%' }}
      opts={{ renderer: 'canvas' }}
    />
  );
};

export default WeatherTrafficChart;
