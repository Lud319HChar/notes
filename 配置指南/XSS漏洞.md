---
tags: [安全, Web]
created: 2026-06-01
---

# XSS漏洞

## 概念

跨站脚本攻击（Cross-Site Scripting，XSS）指攻击者将恶意脚本注入可信网站，当用户访问时脚本在浏览器中执行，可窃取 Cookie、Session Token、用户输入等敏感信息。主要分为存储型、反射型和 DOM 型三类。

## 在 AI 生成代码中的严重性

Georgetown CSET 研究显示：**86% 的 AI 生成代码样本存在 XSS 漏洞**。这不是对抗性提示的结果，而是来自正常的开发者请求——AI 产生了功能正常的 UI 代码，但在输出编码方面完全缺失安全防护。

核心原因：
1. AI 训练数据中大量代码缺少输出转义（HTML 实体编码、JavaScript 转义等）
2. AI 优先满足"页面能正常渲染"，而非"输入被安全处理"
3. 代码审查通常关注 UI 是否正常显示，不会逐行检查 XSS 防护
4. 现代前端框架虽默认转义，但 AI 生成的原始 HTML/JS 拼接代码绕过此保护

## 与 localStorage 的联动风险

XSS 一旦成功，攻击脚本可直接读取 [[localStorage与浏览器存储安全|localStorage]] 中存储的所有数据，包括 API 密钥、用户 Token、配置信息等。
