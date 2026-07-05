---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_773d052e755211f1aabe5254007bceed
    ReservedCode1: Eiz35j6qxqL0mzmHjQsgaaK/MjuT3OwKZm4PPVLYesGa9gKeRRZEyQRtuED5OFXuLwRdFjn0GhRfDQqiAPU9pOc5cT1TkITV7j/nJqek+rKlh4J4r3459Ej/iSjmi8HicnCK55ggyT2nvDks5vrqgV8v8Kl3pn6WwtZ7+n+ufNyI7QRKv4ft5Xaf6dk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_773d052e755211f1aabe5254007bceed
    ReservedCode2: Eiz35j6qxqL0mzmHjQsgaaK/MjuT3OwKZm4PPVLYesGa9gKeRRZEyQRtuED5OFXuLwRdFjn0GhRfDQqiAPU9pOc5cT1TkITV7j/nJqek+rKlh4J4r3459Ej/iSjmi8HicnCK55ggyT2nvDks5vrqgV8v8Kl3pn6WwtZ7+n+ufNyI7QRKv4ft5Xaf6dk=
---



# Angry AI - 全能代码审查 Agent

Angry AI 是一套全自主的 AI 代码审查系统，基于本地 LLM（通过 Ollama）运行，支持任意语言和构建系统，从审查到修复到构建验证再到提交，全流程无人值守。

---

## 一、核心项目：Angry AI - Universal Code Reviewer

> GitHub: [emidln/ai-code-reviewer](https://github.com/emidln/ai-code-reviewer)

### 概述

Angry AI 最初为 FreeBSD 源码树审计而创建，但设计为完全通用，适用于任何代码库。其核心理念是：**AI 不仅要发现问题，还要修复问题、通过构建验证、失败后自我迭代，直到构建成功才提交代码**。

### 工作流

```
目录（Directory）→ 文件（File）→ 函数（Function）
     ↓
编辑源文件（自动修复）
     ↓
运行构建命令（验证修改）
     ↓
  构建成功？──否→ 分析错误 → 修复 → 重新构建（迭代）
     ↓ 是
提交代码 → 进入下一个目录
```

**构建和提交以目录为单位进行**，不是按文件或函数。确保每个目录的修改都经过完整构建验证后才提交。

### 核心特性

| 特性 | 说明 |
|------|------|
| **通用** | 支持任意编程语言和构建系统（Make / CMake / Cargo / Go / pytest / npm 等） |
| **可扩展** | 按函数分块处理，800+ 行文件自动拆分为多个函数块，无超时和内存问题 |
| **安全** | 每次修改都通过构建系统测试，构建失败则迭代修复直到成功 |
| **自主运行** | 可连续运行数小时，自动遍历整个目录树进行审查 |
| **智能** | 通过 Ollama 调用本地 LLM 进行智能分析 |
| **并行** | 可选的并发文件处理（实验性功能），提升审查速度 |
| **自愈** | 自动检测死循环、从构建失败中学习、记录系统性问题 |
| **密钥扫描** | 提交前自动扫描密钥和敏感信息，防止泄露 |

### 多角色系统（Persona）

Angry AI 最独特的设计是内建多个审查角色，每种角色有不同侧重点和"人格"。

| 角色 | 侧重点 | 语气风格 | 适用场景 |
|------|--------|----------|----------|
| **freebsd-angry-ai** | 安全（默认） | 冷酷无情 | 生产环境审计，已在 FreeBSD 源码树验证 |
| **security-hawk** | 安全（极端） | 偏执多疑 | 高价值目标、合规审计 |
| **performance-cop** | 性能/效率 | 严厉苛刻 | 热路径优化、可扩展性分析 |
| **friendly-mentor** | 学习指导 | 鼓励支持 | 新人培训、代码入门 |

**默认角色 freebsd-angry-ai** 名为 "The FreeBSD Commit Blocker"，已验证发现 8+ 严重漏洞，包括缓冲区溢出、TOCTOU 竞态条件、整数溢出等。

### 技术栈

- Python 3.8+
- PyYAML（配置文件解析）
- Ollama（本地 LLM 推理服务）
- 推荐模型：qwen2.5-coder:32b 或任意 Ollama 支持的代码模型

### 快速上手

```bash
# 安装依赖
pip install pyyaml

# 安装并启动 Ollama（在 GPU 机器上）
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5-coder:32b
OLLAMA_HOST=0.0.0.0:11434 ollama serve

# 配置
cd angry-ai
cp config.yaml.defaults config.yaml
vim config.yaml  # 设置 source.root 和 build_command
```

---

## 二、Cursed Code Reviewer

**定位**：诅咒主题的 AI 代码审查器，将代码审查包装为"恶魔高级开发者"的体验。

- **构建者**：Kiro（AI 辅助全栈开发平台）构建
- **技术栈**：全栈应用（AWS serverless 架构）
- **特色**：以黑暗幽默和万圣节主题语言交付代码反馈，让代码审查变得"有趣且折磨"
- **来源**：Michael Cuypers, "Building Cursed Code Reviewer", dev.to [待核实]

与 Angry AI 的严肃安全审计不同，Cursed Code Reviewer 更偏向娱乐化体验，但底层同样基于 AI 分析代码问题。

---

## 三、Agentic Coding 概念

> Agentic Coding 是 AI 软件开发模式从 Copilot（"人写代码，AI 补全"）向"AI 主导决策，自动执行"的演进。

### 核心定义

在 Agentic Coding 模式下，AI 不再仅仅是补全工具，而是转变为能自主规划任务、选择技术栈、操作文件系统甚至执行命令的智能体（Agent）。

### 时间线

- **2025 年**：被视为 Agent 元年，AI 编程 Agent 从概念走向产品
- **2026 年**：Agentic Coding 进入加速落地期，迭代速度大幅加快
  - Anthropic 发布《2026 Agentic Coding Trends Report》
  - Apple WWDC 2026 宣布 Xcode 引入 Agentic Coding 功能
- **典型任务消耗**：一项 Agentic Coding 任务平均消耗约 417 万 token

### 关键转变

| 维度 | Copilot 模式 | Agentic Coding 模式 |
|------|-------------|-------------------|
| **角色** | AI 辅助，人主导 | AI 主导决策，自动执行 |
| **范围** | 文件级（当前文件上下文） | 项目级（全仓库读写） |
| **协作** | 单模型单次响应 | 多 Agent 协同调用 |
| **资源消耗** | 数千 token/次 | 数百万 token/任务 |

### 典型工作流

1. **意图理解**：AI 处理用户输入的模糊指令
2. **产生决策**：AI 自主决定引入哪些第三方库、选择哪个版本
3. **执行决策**：AI 自动生成依赖清单文件并执行安装命令
4. **迭代验证**：构建失败 → 分析错误 → 修复 → 重新构建

### 安全风险

控制权转移引入了新的攻击面，其中最突出的是"幽灵依赖"供应链安全风险——AI 自主选择依赖时可能引入恶意或过时的包 [AI推断]。

> 来源：百度百科 "Agentic Coding" 词条 [待核实]；DEV Community, "Agentic Coding in 2026" [待核实]

---

## 关联笔记

- 同类：[[开源项目架构分析工具集]] — 从快速看图到 AI 编程的完整工具链
- 深入：[[Sourcegraph 代码智能平台]] — 企业级代码图索引，与自主审查互补
- 应用于：[[MinerU]] — 文档解析，与代码审查工具链配合
- 工具：repomix — 将代码仓库打包为 AI 友好格式，Angry AI 的替代输入方式
- 来源：Angry AI GitHub 仓库 (emidln/ai-code-reviewer), 2026

---

> **最后更新**: 2026-07-01 | 综合 GitHub、百度百科、dev.to 及搜索信息整理
>
> *（本文内容由 AI 辅助生成与整理，Angry AI 项目信息来自 GitHub 仓库 emidln/ai-code-reviewer，Agentic Coding 概念综合多源资料，标注 [待核实] 的条目建议使用前验证）*
*（内容由AI生成，仅供参考）*
