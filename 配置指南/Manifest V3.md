---
tags: [安全, 浏览器扩展]
created: 2026-06-01
---

# Manifest V3

## 简介

Manifest V3（MV3）是 Google Chrome 扩展平台的新一代清单规范，于 2021 年发布，旨在提升扩展的安全性、隐私性和性能。Google 已逐步淘汰 Manifest V2。

## 关键变化

| 变化 | V2 | V3 |
|------|----|----|
| 后台脚本 | 持久化 Background Page | Service Worker（非持久化） |
| 网络请求拦截 | `webRequest`（可阻塞） | `declarativeNetRequest`（声明式） |
| 远程代码执行 | 允许 | 禁止（代码必须打包在扩展内） |
| 权限模型 | 安装时一次性授权 | 可按需申请、用户可逐项控制 |

## 安全影响

- **正向**：禁止远程代码执行减少了供应链攻击面；声明式网络请求限制了数据拦截能力
- **局限**：攻击者仍可滥用声明式规则、Service Worker 持久化绕过技术、以及通过合法权限（如 `storage`、`cookies`）实施数据窃取。MV3 不是万能药——详见 [[Chrome扩展安全风险]]
