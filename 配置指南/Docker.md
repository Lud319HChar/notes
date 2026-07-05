---
tags: [配置指南, 工具, Docker, 容器化, 部署]
category: 配置指南
status: completed
created: 2026-06-03
updated: 2026-06-09
aliases: [Docker容器, Docker部署, 容器化平台]
---

# Docker

Docker 是一个开源的**容器化平台**，通过将应用及其依赖打包为轻量级、可移植的容器，实现"一次构建，处处运行"。GitHub 仓库：[docker](https://github.com/docker)。

## 核心概念

- **镜像（Image）**：应用的只读模板，包含运行环境和代码。
- **容器（Container）**：镜像的运行实例，相互隔离且资源可控。
- **Docker Compose**：编排多容器应用的工具，通过 YAML 文件一键启动完整服务栈。

## 在英语学习场景中的应用

以 **earthworm** 项目为例，该项目支持通过 Docker 进行**私有化部署**：

1. 用户无需手动配置 Node.js、PostgreSQL、pnpm 等复杂环境。
2. 只需一条 `docker-compose up` 命令，即可在本地启动完整的英语学习平台（前端 + 后端 + 数据库）。
3. 所有学习数据（生词、进度、统计）存储在本地容器中，完全由用户掌控，保障隐私。

这种模式让非技术用户也能轻松拥有专属的英语学习服务器，而开发者则可以更高效地搭建本地开发环境参与贡献。

## 相关笔记

- [[SQLite]]：earthworm 的另一种轻量级数据存储方案