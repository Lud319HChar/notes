---
tags: [开源工具, 旅游规划, 自托管, 旅行追踪, Django, SvelteKit, PostGIS]
category: 实用开源工具
subcategory: 旅游规划
created: 2026-06-15
updated: 2026-06-15
stars: 3000
license: GPL-3.0
repo: https://github.com/seanmorley15/AdventureLog
---

# AdventureLog

AdventureLog 是一个**自托管旅行追踪与规划平台**，侧重于旅行日志记录、世界地图可视化和协作行程规划。由开发者 Sean Morley 创建，旨在让用户完全掌控自己的旅行数据。

- **GitHub**：[seanmorley15/AdventureLog](https://github.com/seanmorley15/AdventureLog)
- **Stars**：3,000 | **License**：GPL-3.0 | **最新版本**：v0.12.0

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | Django REST API + PostGIS |
| 前端 | SvelteKit |
| 地图 | MapLibre |
| 数据库 | PostgreSQL + PostGIS |
| 部署 | Docker |

## 核心功能

### 旅行日志
- **目的地记录**：GPS 坐标、访问日期、描述、评分
- **自定义分类**：如"国家公园""隐藏宝地""数字游民据点"
- **隐私控制**：可标记公开/私密地点
- **世界旅行书**：自动统计已访问国家和地区，视觉化成就系统

### 交互式地图
- MapLibre + PostGIS 渲染，支持标准/卫星/3D 地形视图
- 点击地图即时添加新地点
- 按状态/类别/日期范围筛选
- 地理空间查询优化，支持数千个地点无延迟

### 协作行程规划
- 多日行程拖拽式编排
- 航班详情、住宿备注、清单、预算追踪、外部链接
- **实时协作**：旅行同伴可同时编辑

### 媒体管理
- 上传 GPX 轨迹、照片附件
- 活动详细统计（徒步、皮划艇等）

## 部署

通过 Docker 部署，支持完整自托管。

## 与 TREK 对比

| 维度 | AdventureLog | [[TREK]] |
|------|-------------|----------|
| 定位 | 旅行日志 + 追踪 | 旅行规划 + 管理 |
| 前端 | SvelteKit | React 18 |
| 数据库 | PostgreSQL + PostGIS | SQLite |
| 预算管理 | 基础 | 多币种饼图、按人拆分 |
| PWA | 不支持 | 完整 PWA 离线支持 |
| 协作 | 实时协作 | WebSocket 实时同步 + SSO + 2FA |

## 与我相关

- 与 [[TREK]] 同为自托管旅行工具，定位互补：TREK 偏规划管理，AdventureLog 偏日志追踪
- 可与 [[TREK]] 搭配使用覆盖旅行全流程
*（内容由AI生成，仅供参考）*
