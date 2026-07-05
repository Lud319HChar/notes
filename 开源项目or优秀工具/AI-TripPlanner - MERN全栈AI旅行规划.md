---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_a5938e6d68a911f18805525400d9a7a1
    ReservedCode1: 1wSpvmqUkvLsVUNR2IPd0CXgKVW7nEn5tkIjnclT3uWxYXh3gRMaGzZfDWh5Hz6oWMRat9bjRXAPELPHjRX5rTPQcfBJUMuv6DNIfT9RTBT+8ZPOx2EIh6TsmAXETyVMaivwwv2Tp1nai9HlVlFw+fniwu0aXC98UOl6Eh2IAB24bYFXkcE3zDzZwbA=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_a5938e6d68a911f18805525400d9a7a1
    ReservedCode2: 1wSpvmqUkvLsVUNR2IPd0CXgKVW7nEn5tkIjnclT3uWxYXh3gRMaGzZfDWh5Hz6oWMRat9bjRXAPELPHjRX5rTPQcfBJUMuv6DNIfT9RTBT+8ZPOx2EIh6TsmAXETyVMaivwwv2Tp1nai9HlVlFw+fniwu0aXC98UOl6Eh2IAB24bYFXkcE3zDzZwbA=
---



# AI-TripPlanner

AI-TripPlanner 是一个 **MERN 全栈 AI 旅行规划平台**，核心亮点是**零付费 API 依赖**——全部使用 Google Gemini AI 与开源地图服务（OpenStreetMap/Nominatim/Overpass/OSRM）。

- **GitHub**：[ladHarsh/AI-TripPlanner](https://github.com/ladHarsh/AI-TripPlanner)
- **在线演示**：https://trips-planner-blue.vercel.app/

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | React 18 SPA + Tailwind CSS + Framer Motion + React Router |
| 后端 | Node.js + Express REST API |
| 数据库 | MongoDB + Mongoose |
| AI | Google Gemini AI |
| 地图 | OpenStreetMap（0 成本） |
| 地理编码 | Nominatim（0 成本） |
| 周边发现 | Overpass API（0 成本） |
| 路线 | OSRM（Open Source Routing Machine，0 成本） |
| 实时通信 | Socket.IO |
| 认证 | JWT 双 Token（Access 15min + Refresh 7d） |

## 核心功能

### AI 行程规划
- 基于用户偏好（预算、时长、兴趣、旅行风格）的个性化行程生成
- 每日结构化计划（活动、餐饮、交通）
- 1-30+ 天多日支持
- 每项活动和每天的成本明细

### 零成本地图生态
- OpenStreetMap 实时位置追踪
- Nominatim 地址→坐标转换
- Overpass API 周边兴趣点发现（餐厅、景点、公园等）
- OSRM 路线优化与导航

### 安全用户系统
- JWT 双 Token 认证（Access Token 15min + Refresh Token 7d HTTP-only Cookie）
- bcrypt 14 轮密码哈希
- 5 次失败锁定 + 敏感端点速率限制
- "记住我"持久登录

### 现代 UI
- Framer Motion 动画、响应式设计（桌面/平板/移动端）
- Socket.IO 实时更新
- 用户仪表板：已保存行程、历史记录、偏好管理

## 系统架构

```
React SPA (前端)
  ├── Tailwind CSS + Framer Motion
  ├── React Router + React Query
  └── Axios (interceptors)
        │
Node.js + Express (后端)
  ├── MongoDB + Mongoose
  ├── JWT Auth (dual-token)
  ├── Socket.IO
  ├── Winston (日志) + Helmet (安全)
  └── 模块化路由/服务层
```

## 与我相关

- 同为 AI 驱动旅行规划，与 [[TripStar]] 和 [[Trip_Agents]] 不同，AI-TripPlanner 非多智能体，而是基于 Gemini 的单模型推理 + 免费开源地图栈
- 零付费 API 依赖的架构设计值得参考，与 [[Roadbook]] 的免费优先思路一致
- JWT 双 Token 认证模式可借鉴
*（内容由AI生成，仅供参考）*
