<div align="center">

# Real-world Data Hub

**现实世界数据智能平台**

<br>

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![ECharts](https://img.shields.io/badge/ECharts-5-AA344D?style=for-the-badge&logo=apacheecharts&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00B945?style=for-the-badge)

<br>

聚合 11 种城市数据源 · 智能分析引擎 · 告警监控 · 场景模拟 · 数据对比

[快速开始](#-快速开始) · [功能特性](#-功能特性) · [API 文档](#-api-端点) · [项目结构](#-项目结构)

<br>

![demo](https://img.shields.io/badge/Demo-localhost:3000-blue?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIj48cmVjdCB4PSIyIiB5PSIzIiB3aWR0aD0iMjAiIGhlaWdodD0iMTQiIHJ4PSIyIi8+PGxpbmUgeDE9IjgiIHkxPSIyMSIgeDI9IjE2IiB5Mj0iMjEiLz48bGluZSB4MT0iMTIiIHkxPSIxNyIgeDI9IjEyIiB5Mj0iMjEiLz48L3N2Zz4=)

</div>

---

## 功能特性

### 数据聚合层

```
┌─────────────────────────────────────────────────────────────────┐
│                        11 种城市数据源                           │
├──────────┬──────────┬──────────┬──────────┬──────────┬──────────┤
│ 🌤 天气  │ 🚗 交通  │ 🌿 空气  │ ⚡ 能源  │ 🚌 公交  │ 🅿️ 停车  │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ 🎉 活动  │ 📱 社交  │ 📈 经济  │ 🚨 应急  │ 🏖 旅游  │          │
└──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     智能数据对齐 & 聚合                          │
└─────────────────────────────────────────────────────────────────┘
```

### 分析引擎

| 能力 | 技术实现 | 输出 |
|:-----|:---------|:-----|
| **相关性分析** | Pearson 相关系数 + 显著性检验 | 热力图 + 强度判定 |
| **滞后分析** | 时间序列交叉相关 | 最佳滞后时间 + 因果推测 |
| **异常检测** | Z-Score 统计方法 | 异常点定位 + 严重级别 |
| **趋势预测** | 多项式回归 (scikit-learn) | 未来趋势 + 置信区间 |
| **AI 洞察** | 自然语言生成引擎 | 多角度分析报告 |

### 核心功能模块

<table>
<tr>
<td width="50%" valign="top">

**🚨 告警监控**

实时监测 11 种数据源，按严重级别自动分类告警：

- `CRITICAL` - 严重告警，需立即处理
- `WARNING` - 警告提示，关注潜在风险
- `INFO` - 信息通知，数据异常波动

支持自定义阈值配置，告警历史追溯。

</td>
<td width="50%" valign="top">

**🎯 场景模拟**

What-If 分析引擎，模拟不同条件下城市运行状态：

- 🌧️ 暴雨天气 → 交通拥堵 + 应急响应
- 🌡️ 极端高温 → 能源消耗 + 公共健康
- 🚗 高峰时段 → 车流压力 + 停车需求
- 🎉 大型活动 → 区域影响 + 社交热度
- 🏖️ 节假日 → 旅游消费 + 交通模式

</td>
</tr>
<tr>
<td width="50%" valign="top">

**⚖️ 数据对比**

多维度对比分析，揭示数据背后的规律：

- 工作日 vs 周末差异分析
- 24 小时模式识别（高峰/低谷）
- 任意时段对比（环比变化）

</td>
<td width="50%" valign="top">

**📊 报告 & 导出**

自动生成结构化分析报告，支持多格式导出：

- 结构化 JSON 报告
- 自然语言文本报告
- CSV 数据导出（按数据源）
- 全量 JSON 数据包

</td>
</tr>
</table>

---

## 快速开始

### 方式一：启动脚本

```bash
# 克隆仓库
git clone https://github.com/HallwayCheung/real-world-data-hub.git
cd real-world-data-hub

# Mac / Linux
chmod +x start.sh && ./start.sh

# Windows
start.bat
```

### 方式二：手动启动

<details>
<summary><b>后端启动</b></summary>

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端运行于 `http://localhost:8000`

</details>

<details>
<summary><b>前端启动</b></summary>

```bash
cd frontend
npm install
npm start
```

前端运行于 `http://localhost:3000`

</details>

### 访问地址

| 服务 | 地址 | 说明 |
|:-----|:-----|:-----|
| 前端界面 | `http://localhost:3000` | React Dashboard |
| 后端 API | `http://localhost:8000` | FastAPI 服务 |
| Swagger UI | `http://localhost:8000/docs` | 交互式 API 文档 |
| ReDoc | `http://localhost:8000/redoc` | API 参考文档 |

---

## 项目结构

```
real-world-data-hub/
│
├── backend/                            # Python 后端服务
│   ├── app/
│   │   ├── api/                        # RESTful API 端点
│   │   │   ├── health.py               #   健康检查
│   │   │   ├── weather.py              #   天气数据服务
│   │   │   ├── traffic.py              #   交通数据服务
│   │   │   ├── datasources.py          #   多源数据管理
│   │   │   ├── analysis.py             #   相关性分析
│   │   │   ├── predict.py              #   机器学习预测
│   │   │   ├── anomaly.py              #   异常检测
│   │   │   ├── alerts.py               #   告警监控
│   │   │   ├── scenarios.py            #   场景模拟
│   │   │   ├── comparison.py           #   数据对比
│   │   │   ├── report.py               #   报告生成
│   │   │   └── export.py               #   数据导出
│   │   │
│   │   ├── core/                       # 核心基础设施
│   │   │   ├── config.py               #   配置管理
│   │   │   └── database.py             #   数据库引擎
│   │   │
│   │   ├── models/                     # ORM 数据模型
│   │   │   ├── weather.py              #   天气记录
│   │   │   └── traffic.py              #   交通记录
│   │   │
│   │   ├── services/                   # 业务逻辑层
│   │   │   ├── multi_source_generator.py   # 11源数据生成
│   │   │   ├── analysis_engine.py          # 统计分析引擎
│   │   │   ├── insight_generator.py        # AI 洞察生成
│   │   │   ├── prediction_service.py       # ML 预测服务
│   │   │   ├── anomaly_detector.py         # 异常检测器
│   │   │   ├── alert_service.py            # 告警服务
│   │   │   ├── scenario_service.py         # 场景分析
│   │   │   ├── comparison_service.py       # 对比分析
│   │   │   ├── report_generator.py         # 报告生成
│   │   │   └── cache_service.py            # 内存缓存
│   │   │
│   │   └── main.py                     # FastAPI 应用入口
│   │
│   ├── data/                           # SQLite 数据存储
│   └── requirements.txt                # Python 依赖
│
├── frontend/                           # React 前端应用
│   ├── public/
│   │   └── index.html                  # HTML 入口
│   ├── src/
│   │   ├── components/                 # UI 组件
│   │   │   ├── Header.js               #   顶部导航栏
│   │   │   ├── Dashboard.js            #   主仪表盘
│   │   │   ├── CurrentStatus.js        #   实时状态卡片
│   │   │   ├── WeatherTrafficChart.js  #   趋势图表
│   │   │   ├── CorrelationHeatmap.js   #   相关性热力图
│   │   │   ├── InsightPanel.js         #   AI 洞察面板
│   │   │   ├── PredictionPanel.js      #   预测工具
│   │   │   ├── AnomalyPanel.js         #   异常检测面板
│   │   │   ├── AlertPanel.js           #   告警监控面板
│   │   │   ├── ScenarioPanel.js        #   场景分析面板
│   │   │   ├── ComparisonPanel.js      #   数据对比面板
│   │   │   ├── DataSourceOverview.js   #   数据源总览
│   │   │   ├── MultiSourceChart.js     #   多源对比图表
│   │   │   └── ReportPanel.js          #   报告展示面板
│   │   │
│   │   ├── services/
│   │   │   └── api.js                  # Axios 接口封装
│   │   ├── App.js                      # 应用根组件
│   │   └── App.css                     # 全局样式
│   └── package.json                    # Node 依赖
│
├── start.sh                            # Mac/Linux 启动脚本
├── start.bat                           # Windows 启动脚本
└── README.md
```

---

## API 端点

### 基础数据服务

```
GET  /health                              健康检查
GET  /weather?days=7                      天气历史数据
GET  /weather/current                     当前天气快照
GET  /traffic?days=7                      交通历史数据
GET  /traffic/current                     当前交通快照
GET  /datasources                         数据源列表
GET  /datasources/summary                 数据源统计摘要
GET  /datasources/{source_id}             单数据源详情
GET  /datasources/compare/{s1}/{s2}       双源对比
```

### 智能分析服务

```
GET  /analysis/correlation?days=30        Pearson 相关性分析
GET  /analysis/insight?days=30            AI 数据洞察
GET  /analysis/matrix?days=30             完整相关性矩阵
GET  /anomaly?days=30                     异常检测结果
GET  /anomaly/summary?days=30             异常摘要统计
```

### 预测服务

```
POST /predict/traffic                     条件预测（JSON body）
GET  /predict/traffic/quick               快速预测（Query 参数）
GET  /predict/model/info                  模型元信息
POST /predict/model/train?days=30         重新训练模型
```

### 告警与场景

```
GET  /alerts?days=3                       告警列表
GET  /alerts/summary?days=3               告警统计摘要
GET  /alerts/thresholds                   告警阈值配置
GET  /scenarios                           可用场景列表
GET  /scenarios/{scenario_id}?days=7      场景分析结果
POST /scenarios/compare?days=7            多场景对比
```

### 数据对比

```
GET  /comparison/weekday-weekend          工作日 vs 周末
GET  /comparison/hourly-pattern           24 小时模式
GET  /comparison/time-periods             任意时段对比
```

### 报告与导出

```
GET  /report?days=7                       结构化报告
GET  /report/text?days=7                  文本报告
GET  /export/weather/csv?days=30          天气 CSV
GET  /export/traffic/csv?days=30          交通 CSV
GET  /export/all/json?days=30             全量 JSON
```

---

## 数据源详情

<table>
<tr>
<th>数据源</th>
<th>主要指标</th>
<th>更新频率</th>
<th>应用场景</th>
</tr>
<tr>
<td>🌤️ <b>天气</b></td>
<td>温度、湿度、降雨量、风速、天气状况</td>
<td>每小时</td>
<td>出行规划、灾害预警</td>
</tr>
<tr>
<td>🚗 <b>交通</b></td>
<td>车流量、平均速度、拥堵等级、事故数</td>
<td>每小时</td>
<td>路线规划、拥堵预测</td>
</tr>
<tr>
<td>🌿 <b>空气质量</b></td>
<td>AQI、PM2.5、PM10、O3</td>
<td>每小时</td>
<td>健康防护、户外活动</td>
</tr>
<tr>
<td>⚡ <b>能源</b></td>
<td>电力消耗、可再生能源占比、碳排放</td>
<td>每小时</td>
<td>能耗管理、碳中和</td>
</tr>
<tr>
<td>🚌 <b>公共交通</b></td>
<td>客运量、准点率、线路覆盖率</td>
<td>每小时</td>
<td>出行优化、运营调度</td>
</tr>
<tr>
<td>🅿️ <b>停车</b></td>
<td>车位占用率、周转率</td>
<td>每小时</td>
<td>停车引导、容量规划</td>
</tr>
<tr>
<td>🎉 <b>活动</b></td>
<td>活动数量、预计参与人数</td>
<td>每日</td>
<td>人流预测、安保部署</td>
</tr>
<tr>
<td>📱 <b>社交媒体</b></td>
<td>讨论热度、情绪指数</td>
<td>每小时</td>
<td>舆情监控、事件发现</td>
</tr>
<tr>
<td>📈 <b>经济</b></td>
<td>消费指数、就业指数</td>
<td>每日</td>
<td>经济分析、政策评估</td>
</tr>
<tr>
<td>🚨 <b>应急</b></td>
<td>事件数量、响应时间</td>
<td>每小时</td>
<td>应急调度、资源分配</td>
</tr>
<tr>
<td>🏖️ <b>旅游</b></td>
<td>游客数量、酒店入住率</td>
<td>每日</td>
<td>旅游规划、商业决策</td>
</tr>
</table>

---

## 技术架构

```
┌───────────────────────────────────────────────────────────────────┐
│                         前端层 (React 18)                         │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌───────────┐  │
│  │ Dashboard│ │ Charts  │ │ Panels  │ │ Forms   │ │ Services  │  │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └───────────┘  │
│                              │ Axios                              │
└──────────────────────────────┼────────────────────────────────────┘
                               │ HTTP/REST
┌──────────────────────────────┼────────────────────────────────────┐
│                         API 层 (FastAPI)                          │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌───────────┐  │
│  │ Weather │ │ Traffic │ │Analysis │ │Predict  │ │  Alerts   │  │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ └───────────┘  │
└──────────────────────────────┼────────────────────────────────────┘
                               │
┌──────────────────────────────┼────────────────────────────────────┐
│                       服务层 (Services)                           │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐            │
│  │ Generator│ │ Analyzer │ │ Predictor│ │ Detector │            │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐            │
│  │ Alerts   │ │ Scenarios│ │Comparer  │ │ Reporter │            │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘            │
└──────────────────────────────┼────────────────────────────────────┘
                               │
┌──────────────────────────────┼────────────────────────────────────┐
│                       数据层                                      │
│         SQLite + Pandas DataFrame + In-Memory Cache              │
└───────────────────────────────────────────────────────────────────┘
```

---

## 配置

后端配置位于 `backend/app/core/config.py`：

```python
DATABASE_URL = "sqlite:///./data_hub.db"   # 数据库路径
WEATHER_API_KEY = ""                        # 天气 API Key（可选）
CACHE_TTL = 300                             # 缓存过期时间（秒）
APP_NAME = "Real-world Data Hub"
APP_VERSION = "2.0.0"
```

---

## 注意事项

- 当前使用智能模拟数据，数据模式基于真实城市运行规律生成
- 可配置 `WEATHER_API_KEY` 接入 OpenWeatherMap 等真实天气数据
- 预测模型基于历史数据训练，结果仅供决策参考
- AI 洞察为算法自动生成，需结合实际业务场景判断

---

## 许可证

[MIT License](LICENSE)

---

<div align="center">

**Real-world Data Hub** © 2024 · Built with FastAPI + React

</div>
