import React from 'react';

const CurrentStatus = ({ weather, traffic }) => {
  if (!weather || !traffic) return null;

  const getStatusConfig = (level) => {
    if (level < 0.3) return { label: '畅通', color: '#059669', bg: '#ecfdf5' };
    if (level < 0.6) return { label: '缓行', color: '#d97706', bg: '#fffbeb' };
    return { label: '拥堵', color: '#dc2626', bg: '#fef2f2' };
  };

  const getWeatherIcon = (condition) => {
    const icons = {
      sunny: '☀️',
      cloudy: '☁️',
      rainy: '🌧️',
      drizzle: '🌦️',
      cold: '🥶',
    };
    return icons[condition] || '🌤️';
  };

  const status = getStatusConfig(traffic.congestion_level);

  const stats = [
    {
      icon: getWeatherIcon(weather.weather_condition),
      label: '当前温度',
      value: `${weather.temperature}°`,
      sub: weather.weather_condition,
      color: '#d97706',
      bg: '#fffbeb',
    },
    {
      icon: '💧',
      label: '空气湿度',
      value: `${weather.humidity}%`,
      sub: `降雨 ${weather.rainfall}mm`,
      color: '#2563eb',
      bg: '#eff6ff',
    },
    {
      icon: '🚗',
      label: '实时车流',
      value: traffic.vehicle_count,
      sub: `${traffic.average_speed} km/h`,
      color: '#7c3aed',
      bg: '#f5f3ff',
    },
    {
      icon: '📊',
      label: '拥堵状态',
      value: status.label,
      sub: `指数 ${(traffic.congestion_level * 100).toFixed(0)}%`,
      color: status.color,
      bg: status.bg,
    },
  ];

  return (
    <div className="grid grid-4" style={{ marginBottom: '1.5rem' }}>
      {stats.map((stat, index) => (
        <div
          key={index}
          className="card stat-card scale-in"
          style={{ animationDelay: `${index * 0.1}s` }}
        >
          <div className="stat-icon" style={{
            background: stat.bg,
            border: `1px solid ${stat.color}20`,
            fontSize: '1.25rem',
          }}>
            {stat.icon}
          </div>
          <div className="stat-value">{stat.value}</div>
          <div className="stat-label">{stat.label}</div>
          <div className="stat-trend neutral" style={{
            color: stat.color,
            background: stat.bg,
          }}>
            {stat.sub}
          </div>
        </div>
      ))}
    </div>
  );
};

export default CurrentStatus;
