---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_abcf702468a911f1aa625254006c9bbf
    ReservedCode1: s73gFO0vzq3MdOReWAd+fY6T+i+s6Jkdcseb5KnFpREO/2ysZPO9n4IDo9SSvXfOBejPzsUCnjdRDLavwvjV6kDdNwkN0n0Lf1bGTiXpDX6lbvVpCvCLjhtLRmW2QjRViahtpsuJzIHWe405YfsQ/wsSWT4/bPwS95LWhNeo2jak6/xaVbEW9jdJDgo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_abcf702468a911f1aa625254006c9bbf
    ReservedCode2: s73gFO0vzq3MdOReWAd+fY6T+i+s6Jkdcseb5KnFpREO/2ysZPO9n4IDo9SSvXfOBejPzsUCnjdRDLavwvjV6kDdNwkN0n0Lf1bGTiXpDX6lbvVpCvCLjhtLRmW2QjRViahtpsuJzIHWe405YfsQ/wsSWT4/bPwS95LWhNeo2jak6/xaVbEW9jdJDgo=
---



# a_basic_travel_planner

a_basic_travel_planner 是一个**纯前端 Leaflet.js 旅行规划器**，零数据库、零服务器、零后端依赖，三个版本满足从静态展示到交互式编辑的渐进需求。

- **GitHub**：[Oceanpro00/a_basic_travel_planner](https://github.com/Oceanpro00/a_basic_travel_planner)

## 技术栈

- **唯一依赖**：Leaflet.js
- **语言**：Vanilla JavaScript
- **存储**：浏览器 LocalStorage
- **架构**：纯静态文件，可直接部署到任何静态托管

## 三个版本

| 版本 | 定位 | 亮点 | 限制 |
|------|------|------|------|
| v0.1 静态查看器 | 只读地图展示，数据预配置在 `tripData.js` | 最大控制权、轻量嵌入、可交换数据文件 | 需编码能力修改数据 |
| v0.2 交互式规划器 | 浏览器端拖拽式编辑器 | 表单输入、实时预览、拖拽排序 | 逐一手动输入，无自动补全 |
| v0.3 实验版 | 开发中，智能自动补全 | 可视代码格式化、增强渲染 | 开发阶段不稳定 |

## 核心功能

- 响应式地图、自定义标记
- 照片轮播、地点详情
- 移动端优化覆盖层
- （v0.2+）拖拽排序、实时预览
- 导出生成代码用于独立部署

## 适用场景

- 已完成行程的展示/嵌入博客
- 轻量级旅行方案原型
- 开发者学习 Leaflet.js 项目结构
- 无需服务器和后端的极简场景

## 与 Roadbook 对比

| 维度 | a_basic_travel_planner | [[Roadbook]] |
|------|----------------------|-------------|
| 数据库 | 无 | 浏览器 LocalStorage |
| 服务器 | 无需 | Serverless/Docker |
| 地图源 | 单一（Leaflet 默认） | 多源（OSM/高德/Google/ESRI） |
| AI 助手 | 无 | 有 |
| 导出格式 | 代码 | HTML/PNG/ICS |
| 中国本地化 | 无 | 坐标系转换/携程/小红书 |
| 部署复杂度 | 极低（静态文件） | 中（需 Workers 或 Docker） |

## 与我相关

- 同属轻量/地图标记类，与 [[Roadbook]] 形成「极简 → 功能丰富」的光谱
- 适合作为嵌入组件搭配 [[TREK]] 等全功能平台使用
- v0.1 静态模式被其他项目采纳可降低集成门槛
*（内容由AI生成，仅供参考）*
