import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const weatherApi = {
  getWeather: (days = 7) => api.get(`/weather?days=${days}`),
  getCurrentWeather: () => api.get('/weather/current'),
  getWeatherSummary: (days = 7) => api.get(`/weather/summary?days=${days}`),
};

export const trafficApi = {
  getTraffic: (days = 7) => api.get(`/traffic?days=${days}`),
  getCurrentTraffic: () => api.get('/traffic/current'),
  getTrafficPattern: (days = 7) => api.get(`/traffic/pattern?days=${days}`),
};

export const analysisApi = {
  getCorrelation: (days = 30) => api.get(`/analysis/correlation?days=${days}`),
  getInsight: (days = 30) => api.get(`/analysis/insight?days=${days}`),
  getCorrelationMatrix: (days = 30) => api.get(`/analysis/matrix?days=${days}`),
};

export const predictionApi = {
  predictTraffic: (conditions) => api.post('/predict/traffic', conditions),
  quickPredict: (temperature, rainfall) =>
    api.get(`/predict/traffic/quick?temperature=${temperature}&rainfall=${rainfall}`),
  getModelInfo: () => api.get('/predict/model/info'),
  trainModel: (days = 30) => api.post(`/predict/model/train?days=${days}`),
};

export const anomalyApi = {
  getAnomalies: (days = 30) => api.get(`/anomaly?days=${days}`),
  getAnomalySummary: (days = 30) => api.get(`/anomaly/summary?days=${days}`),
};

export const reportApi = {
  getReport: (days = 7) => api.get(`/report?days=${days}`),
  getReportText: (days = 7) => api.get(`/report/text?days=${days}`),
};

export const exportApi = {
  getWeatherCSV: (days = 30) => `${API_BASE_URL}/export/weather/csv?days=${days}`,
  getTrafficCSV: (days = 30) => `${API_BASE_URL}/export/traffic/csv?days=${days}`,
  getAllJSON: (days = 30) => `${API_BASE_URL}/export/all/json?days=${days}`,
};

export const alertApi = {
  getAlerts: (days = 3) => api.get(`/alerts?days=${days}`),
  getAlertSummary: (days = 3) => api.get(`/alerts/summary?days=${days}`),
  getThresholds: () => api.get('/alerts/thresholds'),
};

export const scenarioApi = {
  listScenarios: () => api.get('/scenarios'),
  analyzeScenario: (scenarioId, days = 7) => api.get(`/scenarios/${scenarioId}?days=${days}`),
  compareScenarios: (scenarioIds, days = 7) => api.post(`/scenarios/compare?days=${days}`, scenarioIds),
};

export const comparisonApi = {
  compareWeekdayWeekend: (source = 'traffic', days = 14) =>
    api.get(`/comparison/weekday-weekend?source=${source}&days=${days}`),
  getHourlyPattern: (source = 'traffic', metric = 'vehicle_count', days = 14) =>
    api.get(`/comparison/hourly-pattern?source=${source}&metric=${metric}&days=${days}`),
  compareTimePeriods: (source = 'traffic', days = 14) =>
    api.get(`/comparison/time-periods?source=${source}&days=${days}`),
};

export const healthApi = {
  checkHealth: () => api.get('/health'),
};

export default api;
