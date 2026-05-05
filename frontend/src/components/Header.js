import React, { useState, useEffect } from 'react';
import { healthApi } from '../services/api';

const Header = () => {
  const [status, setStatus] = useState('checking');
  const [time, setTime] = useState(new Date());

  useEffect(() => {
    checkHealth();
    const healthInterval = setInterval(checkHealth, 60000);
    const timeInterval = setInterval(() => setTime(new Date()), 1000);

    return () => {
      clearInterval(healthInterval);
      clearInterval(timeInterval);
    };
  }, []);

  const checkHealth = async () => {
    try {
      await healthApi.checkHealth();
      setStatus('healthy');
    } catch (error) {
      setStatus('error');
    }
  };

  const statusConfig = {
    checking: { color: '#d97706', label: '检查中', bg: '#fffbeb', dot: '#fbbf24' },
    healthy: { color: '#059669', label: '运行正常', bg: '#ecfdf5', dot: '#34d399' },
    error: { color: '#dc2626', label: '连接异常', bg: '#fef2f2', dot: '#f87171' },
  };

  const config = statusConfig[status];

  return (
    <header style={{
      background: 'rgba(255, 255, 255, 0.95)',
      backdropFilter: 'blur(20px)',
      WebkitBackdropFilter: 'blur(20px)',
      borderBottom: '1px solid #e2e8f0',
      padding: '0 2rem',
      position: 'sticky',
      top: 0,
      zIndex: 100,
      boxShadow: '0 1px 3px rgba(15, 23, 42, 0.04)',
    }}>
      <div style={{
        maxWidth: '1480px',
        margin: '0 auto',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        height: '64px',
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <div style={{
            width: '38px',
            height: '38px',
            borderRadius: '10px',
            background: 'linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            boxShadow: '0 2px 8px rgba(79, 70, 229, 0.3)',
          }}>
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z" />
              <polyline points="3.27 6.96 12 12.01 20.73 6.96" />
              <line x1="12" y1="22.08" x2="12" y2="12" />
            </svg>
          </div>
          <div>
            <h1 style={{
              fontSize: '1.125rem',
              fontWeight: '700',
              color: '#0f172a',
              letterSpacing: '-0.02em',
            }}>
              Real-world Data Hub
            </h1>
            <p style={{
              fontSize: '0.6875rem',
              color: '#94a3b8',
              marginTop: '1px',
              letterSpacing: '0.05em',
              textTransform: 'uppercase',
              fontWeight: '500',
            }}>
              智能数据分析平台
            </p>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '1.25rem' }}>
          <div style={{
            display: 'flex',
            alignItems: 'center',
            gap: '0.625rem',
            padding: '0.375rem 0.875rem',
            background: config.bg,
            borderRadius: '9999px',
            border: `1px solid ${config.color}20`,
          }}>
            <div style={{
              width: '8px',
              height: '8px',
              borderRadius: '50%',
              backgroundColor: config.dot,
              boxShadow: `0 0 8px ${config.dot}60`,
              animation: status === 'checking' ? 'pulse 2s infinite' : 'none',
            }} />
            <span style={{
              color: config.color,
              fontSize: '0.8125rem',
              fontWeight: '600',
            }}>
              {config.label}
            </span>
          </div>

          <div style={{
            display: 'flex',
            alignItems: 'center',
            gap: '0.5rem',
            color: '#94a3b8',
            fontSize: '0.8125rem',
            fontFamily: "'JetBrains Mono', monospace",
          }}>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="12" cy="12" r="10" />
              <polyline points="12 6 12 12 16 14" />
            </svg>
            <span style={{ fontWeight: '500' }}>
              {time.toLocaleTimeString('zh-CN', { hour12: false })}
            </span>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
