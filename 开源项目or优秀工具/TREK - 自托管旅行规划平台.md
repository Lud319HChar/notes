---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_8f8ba36f68a911f1aa625254006c9bbf
    ReservedCode1: zJ3gte4vkmKBAHO1vUQqgzC2126aIeboxfv1JE3E4h6rSUQk9kexlt7dxL3G6jJtjXVyHYKCp0O/9tMc49/jQwKaj36AyMLxeI2ng3DCrY3dI+nofSV4+KlOnWXSl+qW62Nq2K9N3Roa/Zb0FEcnLZkhVn9kjQtqSWtpRE3tJTOgVsN3zJzAN0cDxoQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_8f8ba36f68a911f1aa625254006c9bbf
    ReservedCode2: zJ3gte4vkmKBAHO1vUQqgzC2126aIeboxfv1JE3E4h6rSUQk9kexlt7dxL3G6jJtjXVyHYKCp0O/9tMc49/jQwKaj36AyMLxeI2ng3DCrY3dI+nofSV4+KlOnWXSl+qW62Nq2K9N3Roa/Zb0FEcnLZkhVn9kjQtqSWtpRE3tJTOgVsN3zJzAN0cDxoQ=
---



# TREK

TREK（前身 NOMAD）是一个功能非常完整的**自托管旅行规划与管理平台**，将行程规划、预算追踪、打包清单、预订管理、多人实时协作整合在同一系统中，堪称"旅行版 Notion + Google Maps 整合体"。

- **GitHub**：[jozefKruszynski/TREK](https://github.com/jozefKruszynski/TREK)
- **Stars**：5,300+ | **License**：AGPL-3.0 | **版本**：v3.0.22

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | Node.js 22 + Express + SQLite |
| 前端 | React 18 + Vite + Tailwind CSS |
| 地图 | Leaflet + Google Places（可选） |
| 实时通信 | WebSocket |
| PWA | Workbox（Service Worker 缓存） |
| 部署 | Docker Compose |

## 核心功能

### 行程规划
- **拖拽式行程编排**：跨天拖拽重新排序景点，可视化时间线
- **交互式 Leaflet 地图**：照片标记、聚类、路线可视化、自定义图块
- **双重地点搜索**：Google Places（含照片/评分）或免费 OpenStreetMap
- **路线优化器**：自动优化地点顺序，支持导出至 Google Maps
- **天气预测**：Open-Meteo 16 天预报 + 历史气候数据兜底（无需 API Key）

### 旅行管理
- **预订追踪**：航班、住宿、餐厅预订状态 + 确认号 + 文件附件
- **多币种预算**：分类支出饼图、按人/天拆分
- **打包清单**：分类清单、模板、行李重量追踪（iOS 风格重量分布）
- **文档管理**：每行程最多 50MB 附件（机票/PDF/票据）
- **PDF 导出**：完整行程手册（封面、图片、备注）

### 多人协作
- **WebSocket 实时同步**：所有用户即时看到变更
- **基于角色的访问控制**：邀请制，细粒度权限
- **SSO + 2FA**：Google/Apple OIDC 登录 + TOTP 多因素认证
- **群聊与投票**：内置 Collab 插件

### PWA 移动端
- 无需应用商店，直接从浏览器安装到 iOS/Android 主屏幕
- 离线支持：Service Worker 缓存地图瓦片、数据、静态资源
- 全屏原生体验、自定义图标、触摸优化

### 可扩展插件
- **Atlas**：世界旅行地图、访问国家统计、愿望清单、连续记录
- **Vacay**：度假日历（100+ 国家公共假期）、公司假期
- **仪表板小部件**：货币转换器、时区时钟

## 部署

```yaml
# docker-compose.yml 一键部署
version: '3.8'
services:
  trek:
    image: jozefkruszynski/trek:latest
    ports:
      - "3000:3000"
    volumes:
      - ./data:/app/data
```

## 与我相关

- 同属「全功能自托管」类别，与 [[AdventureLog]] 互补（TREK 侧重规划管理，AdventureLog 侧重旅行日志追踪）
- 与 [[OpenTripPlanner]] 在路线规划层面有交集，但 TREK 是消费级应用，OTP 是生产级交通引擎
*（内容由AI生成，仅供参考）*
