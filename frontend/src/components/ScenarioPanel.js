import React, { useState, useEffect } from 'react';

const ScenarioPanel = () => {
  const [scenarios, setScenarios] = useState([]);
  const [selectedScenario, setSelectedScenario] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);

  useEffect(() => {
    fetchScenarios();
  }, []);

  const fetchScenarios = async () => {
    try {
      const response = await fetch('http://localhost:8000/scenarios');
      const data = await response.json();
      setScenarios(data.scenarios || []);
    } catch (err) {
      console.error('Failed to fetch scenarios:', err);
    } finally {
      setLoading(false);
    }
  };

  const analyzeScenario = async (scenarioId) => {
    setSelectedScenario(scenarioId);
    setAnalyzing(true);
    setAnalysis(null);

    try {
      const response = await fetch(`http://localhost:8000/scenarios/${scenarioId}?days=7`);
      const data = await response.json();
      setAnalysis(data.scenario);
    } catch (err) {
      console.error('Failed to analyze scenario:', err);
    } finally {
      setAnalyzing(false);
    }
  };

  const getScenarioIcon = (id) => {
    const icons = {
      heavy_rain: '🌧️',
      extreme_heat: '🌡️',
      rush_hour: '🚗',
      major_event: '🎉',
      holiday: '🏖️',
    };
    return icons[id] || '📊';
  };

  const getScenarioColor = (id) => {
    const colors = {
      heavy_rain: { bg: '#eff6ff', border: '#bfdbfe', text: '#1d4ed8' },
      extreme_heat: { bg: '#fef2f2', border: '#fecaca', text: '#dc2626' },
      rush_hour: { bg: '#fffbeb', border: '#fed7aa', text: '#d97706' },
      major_event: { bg: '#f0fdf4', border: '#bbf7d0', text: '#16a34a' },
      holiday: { bg: '#faf5ff', border: '#e9d5ff', text: '#9333ea' },
    };
    return colors[id] || { bg: '#f8fafc', border: '#e2e8f0', text: '#475569' };
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}>
        <div className="loading-spinner" />
      </div>
    );
  }

  return (
    <div>
      {/* 场景选择 */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(180px, 1fr))',
        gap: '0.75rem',
        marginBottom: '1.5rem',
      }}>
        {scenarios.map((scenario) => {
          const color = getScenarioColor(scenario.id);
          const isSelected = selectedScenario === scenario.id;

          return (
            <button
              key={scenario.id}
              onClick={() => analyzeScenario(scenario.id)}
              style={{
                padding: '1rem',
                background: isSelected ? color.bg : '#fff',
                border: `2px solid ${isSelected ? color.text : '#e2e8f0'}`,
                borderRadius: '12px',
                cursor: 'pointer',
                textAlign: 'left',
                transition: 'all 0.2s',
                transform: isSelected ? 'scale(1.02)' : 'scale(1)',
              }}
            >
              <div style={{ fontSize: '1.5rem', marginBottom: '0.5rem' }}>
                {getScenarioIcon(scenario.id)}
              </div>
              <div style={{
                fontSize: '0.875rem',
                fontWeight: '600',
                color: '#0f172a',
                marginBottom: '0.25rem',
              }}>
                {scenario.name}
              </div>
              <div style={{ fontSize: '0.75rem', color: '#64748b' }}>
                {scenario.description}
              </div>
            </button>
          );
        })}
      </div>

      {/* 分析结果 */}
      {analyzing && (
        <div style={{
          display: 'flex',
          justifyContent: 'center',
          padding: '3rem',
          background: '#f8fafc',
          borderRadius: '12px',
        }}>
          <div className="loading-spinner" />
          <span style={{ marginLeft: '1rem', color: '#64748b' }}>正在分析场景影响...</span>
        </div>
      )}

      {analysis && !analyzing && (
        <div style={{ display: 'grid', gap: '1rem' }}>
          {/* 场景头部 */}
          <div style={{
            background: getScenarioColor(selectedScenario).bg,
            border: `1px solid ${getScenarioColor(selectedScenario).border}`,
            borderRadius: '12px',
            padding: '1.25rem',
          }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '0.75rem' }}>
              <span style={{ fontSize: '2rem' }}>{getScenarioIcon(selectedScenario)}</span>
              <div>
                <h3 style={{ fontSize: '1.125rem', fontWeight: '700', color: '#0f172a', margin: 0 }}>
                  {analysis.name}
                </h3>
                <p style={{ fontSize: '0.8125rem', color: '#64748b', margin: '0.25rem 0 0' }}>
                  {analysis.description}
                </p>
              </div>
            </div>

            {/* 置信度 */}
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <span style={{ fontSize: '0.75rem', color: '#64748b' }}>分析置信度:</span>
              <div style={{
                flex: 1,
                height: '6px',
                background: '#e2e8f0',
                borderRadius: '3px',
                overflow: 'hidden',
              }}>
                <div style={{
                  width: `${(analysis.confidence || 0.85) * 100}%`,
                  height: '100%',
                  background: `linear-gradient(90deg, ${getScenarioColor(selectedScenario).text}, ${getScenarioColor(selectedScenario).text}88)`,
                  borderRadius: '3px',
                }} />
              </div>
              <span style={{
                fontSize: '0.75rem',
                fontWeight: '600',
                color: getScenarioColor(selectedScenario).text,
              }}>
                {((analysis.confidence || 0.85) * 100).toFixed(0)}%
              </span>
            </div>
          </div>

          {/* 场景条件 */}
          <div style={{
            background: '#fff',
            border: '1px solid #e2e8f0',
            borderRadius: '12px',
            padding: '1.25rem',
          }}>
            <h4 style={{
              fontSize: '0.875rem',
              fontWeight: '600',
              color: '#0f172a',
              marginBottom: '1rem',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
            }}>
              <span>📋</span> 场景假设条件
            </h4>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '0.75rem' }}>
              {analysis.conditions && Object.entries(analysis.conditions).map(([key, value]) => (
                <div key={key} style={{
                  padding: '0.75rem',
                  background: '#f8fafc',
                  borderRadius: '8px',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                }}>
                  <span style={{ fontSize: '0.8125rem', color: '#64748b' }}>
                    {key.replace(/_/g, ' ')}
                  </span>
                  <span style={{
                    fontSize: '0.8125rem',
                    fontWeight: '600',
                    color: '#0f172a',
                    fontFamily: "'JetBrains Mono', monospace",
                  }}>
                    {typeof value === 'number' ? value.toFixed(1) : String(value)}
                  </span>
                </div>
              ))}
            </div>
          </div>

          {/* 影响预测 */}
          <div style={{
            background: '#fff',
            border: '1px solid #e2e8f0',
            borderRadius: '12px',
            padding: '1.25rem',
          }}>
            <h4 style={{
              fontSize: '0.875rem',
              fontWeight: '600',
              color: '#0f172a',
              marginBottom: '1rem',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
            }}>
              <span>🔮</span> 影响预测
            </h4>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '0.75rem' }}>
              {analysis.predictions && Object.entries(analysis.predictions).map(([key, value]) => {
                const isPositive = typeof value === 'number' && value > 0;
                const isNegative = typeof value === 'number' && value < 0;

                return (
                  <div key={key} style={{
                    padding: '1rem',
                    background: isNegative ? '#fef2f2' : isPositive ? '#f0fdf4' : '#f8fafc',
                    borderRadius: '10px',
                    textAlign: 'center',
                  }}>
                    <div style={{
                      fontSize: '0.75rem',
                      color: '#64748b',
                      marginBottom: '0.5rem',
                      textTransform: 'capitalize',
                    }}>
                      {key.replace(/_/g, ' ')}
                    </div>
                    <div style={{
                      fontSize: '1.25rem',
                      fontWeight: '700',
                      fontFamily: "'JetBrains Mono', monospace",
                      color: isNegative ? '#dc2626' : isPositive ? '#16a34a' : '#0f172a',
                    }}>
                      {typeof value === 'number' ? (
                        <>
                          {isPositive ? '+' : ''}{value.toFixed(1)}%
                        </>
                      ) : String(value)}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* 影响分析 */}
          {analysis.impact_analysis && (
            <div style={{
              background: '#fff',
              border: '1px solid #e2e8f0',
              borderRadius: '12px',
              padding: '1.25rem',
            }}>
              <h4 style={{
                fontSize: '0.875rem',
                fontWeight: '600',
                color: '#0f172a',
                marginBottom: '1rem',
                display: 'flex',
                alignItems: 'center',
                gap: '0.5rem',
              }}>
                <span>📊</span> 综合影响分析
              </h4>
              <p style={{
                fontSize: '0.875rem',
                lineHeight: '1.6',
                color: '#475569',
              }}>
                {analysis.impact_analysis}
              </p>
            </div>
          )}
        </div>
      )}

      {/* 空状态 */}
      {!analysis && !analyzing && (
        <div style={{
          textAlign: 'center',
          padding: '3rem',
          background: '#f8fafc',
          borderRadius: '12px',
        }}>
          <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>🎯</div>
          <h3 style={{ fontSize: '1rem', fontWeight: '600', color: '#0f172a', marginBottom: '0.5rem' }}>
            选择一个场景进行分析
          </h3>
          <p style={{ fontSize: '0.8125rem', color: '#64748b' }}>
            模拟不同天气和交通条件下系统的响应和影响
          </p>
        </div>
      )}
    </div>
  );
};

export default ScenarioPanel;
