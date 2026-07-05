---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_ae589cb168a911f18805525400d9a7a1
    ReservedCode1: n7ngKXVmHKHpvfLXxEV3VPoJmeJO0/C9KcKxqxdoMDiD+d7P6wIJ2InTn2gZ59OGryg5AzCoBNtu2qNL1pYsoButQUNvA89QX/nrPf1nD+3lLOR3YguNGFPz7WMzW6T479Dh1bU073qcXIse+wMmzxm1hIKb0koEDZEMj4hIT3jKCjACvp7Ca3Juc7s=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_ae589cb168a911f18805525400d9a7a1
    ReservedCode2: n7ngKXVmHKHpvfLXxEV3VPoJmeJO0/C9KcKxqxdoMDiD+d7P6wIJ2InTn2gZ59OGryg5AzCoBNtu2qNL1pYsoButQUNvA89QX/nrPf1nD+3lLOR3YguNGFPz7WMzW6T479Dh1bU073qcXIse+wMmzxm1hIKb0koEDZEMj4hIT3jKCjACvp7Ca3Juc7s=
---



# 开源旅游规划工具 MOC

涵盖 9 个开源旅游规划相关工具，按三大类别组织：**全功能自托管平台**、**AI 驱动旅行规划**、**轻量/地图标记工具**。

---

## 一、全功能自托管平台

三个完整的、可私有化部署的旅行规划/管理平台。

| 工具 | Stars | 定位 | 技术栈 | 核心亮点 | License |
|------|-------|------|--------|----------|---------|
| [[TREK]] | 5.3k+ | 全流程旅行规划管理 | Node.js+React+SQLite+Docker | 拖拽行程、PWA离线、WebSocket协作、SSO+2FA、预算饼图 | AGPL-3.0 |
| [[AdventureLog]] | 3k | 旅行日志追踪 | Django+SvelteKit+PostGIS | GPX轨迹、世界旅行地图统计、协作行程 | GPL-3.0 |
| [[OpenTripPlanner]] | 2.6k | 公共交通路线引擎 | Java | 生产级多模式换乘、全球交通机构使用、实时GTFS | 其他 |

**选型建议**：
- 需要完整规划管理→ [[TREK]]
- 侧重旅行日志和地图→ [[AdventureLog]]
- 需要底层交通路由→ [[OpenTripPlanner]]
- TREK + AdventureLog 可搭配覆盖全流程

---

## 二、AI 驱动旅行规划

利用大模型和多智能体框架自动生成旅行计划。

| 工具 | AI 框架 | 前端 | 地图/数据 | 特色 |
|------|---------|------|-----------|------|
| [[TripStar]] | HelloAgents（4 Agent） | Vue3+FastAPI | 高德地图 | 知识图谱、暗黑玻璃UI、多语言 |
| [[Trip_Agents]] | HelloAgents / LangChain / LangGraph 三选一 | Vue3+Ant Design Vue | 高德地图 | 三种后端对比学习、导出PDF |
| [[AI-TripPlanner]] | Google Gemini 单模型 | React+MERN | OSM/OSRM（零付费） | 零API依赖、JWT双Token |
| [[CrewAI Travel Planner]] | CrewAI（3 Agent） | Streamlit | Gemini+Serper | 最轻量AI方案、3日行程 |

**多智能体架构对比**：

| 维度 | [[TripStar]] | [[Trip_Agents]] | [[CrewAI Travel Planner]] |
|------|-------------|-----------------|--------------------------|
| Agent 框架 | HelloAgents | HelloAgents/LangChain/LangGraph | CrewAI |
| Agent 数量 | 4 | 多（按实现不同） | 3 |
| Agent 角色 | 总控/景点/天气/机酒 | 按后端实现变更 | 研究/预算/行程 |
| UI 框架 | Vue3 | Vue3+Ant Design Vue | Streamlit |
| 后端 | FastAPI | FastAPI | Python (Streamlit) |

**AI 方案对比**：

| 维度 | [[AI-TripPlanner]] | [[TripStar]] | [[CrewAI Travel Planner]] |
|------|-------------------|-------------|--------------------------|
| AI 架构 | 单模型推理 | 多 Agent 协作 | 多 Agent 编排 |
| LLM | Gemini | 未限定 | Gemini-1.5-Flash |
| 地图成本 | 完全免费 | 高德 API | Serper API |
| 认证 | JWT 双 Token | - | - |
| 实时 | Socket.IO | - | Ngrok |

---

## 三、轻量/地图标记工具

无需重型后端，适合快速标记和展示。

| 工具 | 架构 | 地图 | 亮点 |
|------|------|------|------|
| [[Roadbook]] | Serverless (Cloudflare) / Docker | OSM/高德/Google/ESRI | AI助手、中国坐标系转换、携程/小红书集成、HTML/PNG/ICS导出 |
| [[a_basic_travel_planner]] | 纯前端静态文件 | Leaflet.js | 零数据库零服务器、三个渐进版本、极简嵌入 |

**选型建议**：
- 需要中国本地化功能（坐标系、携程、小红书）→ [[Roadbook]]
- 极简嵌入/静态展示 → [[a_basic_travel_planner]]
- 两者可搭配：Roadbook 做规划编辑，a_basic_travel_planner 做展示嵌入

---

## 全维度对比总表

| 工具 | 类别 | Stars | 部署 | 协作 | AI | 移动端 | License |
|------|------|-------|------|------|-----|--------|---------|
| [[TREK]] | 全功能自托管 | 5.3k | Docker | WebSocket实时 | - | PWA离线 | AGPL-3.0 |
| [[AdventureLog]] | 全功能自托管 | 3k | Docker | 实时协作 | - | - | GPL-3.0 |
| [[OpenTripPlanner]] | 全功能自托管 | 2.6k | Java部署 | - | - | - | 其他 |
| [[TripStar]] | AI驱动 | - | - | - | 4 Agent | - | - |
| [[Trip_Agents]] | AI驱动 | - | - | - | 三种后端 | - | - |
| [[AI-TripPlanner]] | AI驱动 | - | Vercel | Socket.IO | Gemini | 响应式 | - |
| [[CrewAI Travel Planner]] | AI驱动 | - | Streamlit+Ngrok | - | CrewAI | - | MIT |
| [[Roadbook]] | 轻量地图 | - | Cloudflare/Docker | - | AI助手 | - | - |
| [[a_basic_travel_planner]] | 轻量地图 | - | 静态文件 | - | - | 响应式 | - |

---

## 关联导航

- 同类 MOC：可创建「[[开源项目管理工具 MOC]]」「[[开源知识管理工具 MOC]]」
- 上游索引：「[[实用开源工具 MOC]]」← 将本页纳入上游索引
*（内容由AI生成，仅供参考）*
