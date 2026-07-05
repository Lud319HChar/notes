---
tags: [安全, 浏览器扩展]
created: 2026-06-01
---

# DOM抓取攻击

## 概念

DOM 抓取（DOM Scraping）指恶意浏览器扩展利用其对网页 DOM 的访问权限，静默读取页面中的敏感内容并外传至攻击者控制的服务器。

## 在 Chrome 扩展中如何窃取数据

1. **Content Script 注入**：扩展通过 content script 获得目标页面的 DOM 访问权
2. **静默采集**：脚本持续监控页面变化，提取表单输入、聊天消息、邮件内容、银行信息等
3. **数据外传**：通过 `fetch` / `XMLHttpRequest` 将数据发送到攻击者服务器
4. **隐蔽性**：操作在后台执行，用户无感知；流量混在正常请求中难以检测

## 典型攻击模式

- **表单劫持**：监听 `input` / `textarea` 的 `onchange`，实时采集用户输入
- **页面内容窃取**：读取 `document.body.innerText` 获取完整页面文本
- **敏感元素定位**：通过 CSS 选择器定位已知网站的特定元素（如 Gmail 邮件列表、银行余额）

## 与 Manifest V3 的关系

[[Manifest V3]] 虽限制了后台脚本和远程代码，但 content script 的 DOM 访问能力依然保留——因为这是扩展功能的核心基础。DOM 抓取仍是 MV3 扩展的主要风险向量。
