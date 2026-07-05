---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_517e74596a2e11f1aa625254006c9bbf
    ReservedCode1: VsY3qCN/iKuGZ+cbqB02M7ciwaNtrW93LKoGuRB/HO2JLxyGcPlndzGiJfhsj+fGMJrQetEn3FzUD1LoMQhH7+FbwgAWTbCOiDHrREb+iEaVYOFR1p/w9RYv14KHWTGHpj/23fEDxH1QAwqy3DtsQeHnp6/zUNa3lHN7eZtOwkcoV2lxS+OIOXRk52E=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_517e74596a2e11f1aa625254006c9bbf
    ReservedCode2: VsY3qCN/iKuGZ+cbqB02M7ciwaNtrW93LKoGuRB/HO2JLxyGcPlndzGiJfhsj+fGMJrQetEn3FzUD1LoMQhH7+FbwgAWTbCOiDHrREb+iEaVYOFR1p/w9RYv14KHWTGHpj/23fEDxH1QAwqy3DtsQeHnp6/zUNa3lHN7eZtOwkcoV2lxS+OIOXRk52E=
---



# Agent Skills - addyosmani 工程技能包

> **GitHub**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — **45.4k+ stars**
>
> 本质：将**生产级工程技能**打包为 AI 可遵循的**结构化工作流**，让 AI 编码代理在软件开发的每个阶段遵循资深工程师的最佳实践。

---

## 一、核心设计理念

```
  DEFINE          PLAN           BUILD          VERIFY         REVIEW          SHIP
 ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐      ┌──────┐
 │ Idea │ ───▶ │ Spec │ ───▶ │ Code │ ───▶ │ Test │ ───▶ │  QA  │ ───▶ │  Go  │
 │Refine│      │  PRD │      │ Impl │      │Debug │      │ Gate │      │ Live │
 └──────┘      └──────┘      └──────┘      └──────┘      └──────┘      └──────┘
  /spec          /plan          /build        /test         /review       /ship
```

6 个生命周期阶段 × 7 个斜杠命令，覆盖**全开发生命周期**。每个命令自动激活对应技能。

### 斜杠命令对照表

| 阶段 | 命令 | 核心原则 |
|------|------|---------|
| 定义 | `/spec` | Spec before code — 先写规格再写代码 |
| 规划 | `/plan` | Small, atomic tasks — 小颗粒原子任务 |
| 构建 | `/build` | One slice at a time — 逐切片增量实现 |
| 验证 | `/test` | Tests are proof — 测试即证明 |
| 审查 | `/review` | Improve code health — 改善代码健康 |
| 简化 | `/code-simplify` | Clarity over cleverness — 清晰胜过聪明 |
| 发布 | `/ship` | Faster is safer — 更快更安全 |

> **/build auto**：自动生成计划并逐一实现所有任务，测试驱动、逐任务提交，遇到失败或风险步骤自动暂停。

---

## 二、技能体系（24 个技能）

### Meta — 元技能

| 技能 | 用途 |
|------|------|
| `using-agent-skills` | 将任务映射到正确的技能工作流，定义共享操作规则 |

### Define — 定义阶段

| 技能 | 用途 | 触发条件 |
|------|------|---------|
| `interview-me` | 一问一答式访谈，挖掘用户真正需求（目标 ~95% 置信度） | 需求不明确 |
| `idea-refine` | 发散/收敛思维，将模糊想法转化为具体方案 | 有粗略概念需探索 |
| `spec-driven-development` | 编写 PRD：目标/命令/结构/代码风格/测试/边界 | 启动新项目/新功能/重大变更 |

### Plan — 规划阶段

| 技能 | 用途 |
|------|------|
| `planning-and-task-breakdown` | 将规格拆解为小颗粒可验证任务，含验收标准和依赖排序 |

### Build — 构建阶段

| 技能 | 用途 |
|------|------|
| `incremental-implementation` | 薄垂直切片：实现→测试→验证→提交，特性开关、安全默认值 |
| `test-driven-development` | 红-绿-重构，测试金字塔（80/15/5），DAMP over DRY，Beyonce 规则 |
| `context-engineering` | 在正确时间给 Agent 喂正确信息：规则文件、上下文打包、MCP 集成 |
| `source-driven-development` | 每个框架决策基于官方文档：验证→引用→标注未验证项 |
| `doubt-driven-development` | 对抗式全新上下文审查：声明→提取→质疑→调和→停止 |
| `frontend-ui-engineering` | 组件架构、设计系统、状态管理、响应式设计、WCAG 2.1 AA |
| `api-and-interface-design` | 契约优先设计：先定义接口再实现 |

---

## 三、平台支持

| 平台 | 安装方式 | 推荐度 |
|------|---------|:---:|
| **Claude Code** | 插件市场一行安装：`/plugin marketplace add addyosmani/agent-skills` | ★★★★★ |
| **Cursor** | 复制 SKILL.md 到 `.cursor/rules/` | ★★★★ |
| **Gemini CLI** | `gemini skills install https://github.com/addyosmani/agent-skills.git --path skills` | ★★★★ |
| **Windsurf** | 添加技能内容到 Windsurf rules 配置 | ★★★ |
| **OpenCode** | 通过 AGENTS.md + `skill` 工具调用 | ★★★ |
| **GitHub Copilot** | 使用 `agents/` 作为 Copilot 角色，技能内容放入 `.github/copilot-instructions.md` | ★★★ |
| **Kiro IDE** | 技能存放于 `.kiro/skills/` | ★★★ |
| **Codex / 其他 Agent** | 技能为纯 Markdown，直接放入系统提示或指令文件 | ★★★ |

---

## 四、技能自动激活机制

技能也可根据开发活动**自动激活**：
- 设计 API → 自动触发 `api-and-interface-design`
- 构建 UI → 自动触发 `frontend-ui-engineering`
- 写测试 → 自动触发 `test-driven-development`
- 切换任务或输出质量下降 → 自动触发 `context-engineering`
- 高风险场景（生产/安全/不可逆）→ 自动触发 `doubt-driven-development`

---

## 五、相关笔记导航

- **工具：** [[Trae Agent Skills 部署指南]] — 在 Trae IDE 中部署 addyosmani 技能套件的实操指南
- **向上：** [[awesome MOC]] — 开源项目与优秀工具总索引
- 📂 **配置指南/** — AI 工具配置相关笔记目录

---

*内容由AI辅助生成，人工审核*
*（内容由AI生成，仅供参考）*
