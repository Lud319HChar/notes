---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_53ecc2806a2e11f1aa625254006c9bbf
    ReservedCode1: DBwyY3nk6VfZhL78B5/OHvVWio6zZ5Tyn6JzJWoT3ZOP+KQdtf133txOEAhbdtsZVZB5gWVt4SCDEkt6SdKclImidfl2Uhe6lAPjQPEazKYbn99jEOfhMCmkCINqqDNBuZVEp9RwZTprGp4Q5S3qEJeJZiVLBqVLLW89xMlLp4/Gdy2jYSh76vlC7Ls=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_53ecc2806a2e11f1aa625254006c9bbf
    ReservedCode2: DBwyY3nk6VfZhL78B5/OHvVWio6zZ5Tyn6JzJWoT3ZOP+KQdtf133txOEAhbdtsZVZB5gWVt4SCDEkt6SdKclImidfl2Uhe6lAPjQPEazKYbn99jEOfhMCmkCINqqDNBuZVEp9RwZTprGp4Q5S3qEJeJZiVLBqVLLW89xMlLp4/Gdy2jYSh76vlC7Ls=
---



# Trae Agent Skills 部署指南

> Trae 原生支持 **Agent Skills 标准**，可将外部工程技能包（如 [[Agent Skills - addyosmani 工程技能包]]）一键导入使用。

---

## 一、目录结构

Trae 中项目级技能的存放位置：

```
项目根目录/
└── .trae/
    └── skills/
        └── {skill_name}/
            └── SKILL.md          # 核心指令文件（必须大写）
```

- **全局技能**：对所有项目生效，路径由 Trae 内部管理
- **项目技能**：仅对当前项目生效，存放在 `.trae/skills/`
- `.trae/` 下还会生成 `skill-config.json` 记录禁用的技能列表

---

## 二、三种创建方式

### 方式一：对话一键生成

在 Trae SOLO 模式中直接用自然语言描述需求，AI 自动生成 SKILL.md 并创建对应目录。

示例 Prompt：
```
帮我创建一个代码审查 Skill，要求：
- 检查逻辑错误、性能瓶颈、安全漏洞
- 输出格式：问题摘要 → 详细分析 → 优化代码
- 中文回复，语气专业友好
```

**适用**：新手入门、简单技能、快速原型

### 方式二：设置面板手动创建

1. 进入 **设置 > 技能与命令**
2. 点击「创建」，选择 **全局 / 项目**
3. 填写：
   - **技能名称**：简短有辨识度
   - **描述**：说明技能功能及触发条件
   - **指令**：AI 应遵循的规则
4. 点击「确认」

**适用**：精确控制、复杂技能

### 方式三：导入外部 SKILL.md 或 .zip

1. 进入 **设置 > 技能与命令**
2. 点击「创建」，选择技能类型
3. 上传 `SKILL.md` 文件或包含 SKILL.md 的 `.zip` 文件
4. Trae 自动分析并填充字段
5. 按需修改后确认

**适用**：社区技能复用、团队共享

---

## 三、在 Trae 中部署 addyosmani/agent-skills

### 3.1 推荐导入的技能

从 [[Agent Skills - addyosmani 工程技能包]]（24 个技能中）以下 5 个最适合导入 Trae：

| 技能 | 推荐原因 |
|------|---------|
| `spec-driven-development` | 先写规格再写代码，防止需求漂移 |
| `test-driven-development` | 红-绿-重构 + 测试金字塔，适合逻辑密集型项目 |
| `planning-and-task-breakdown` | 将模糊需求拆解为可执行原子任务 |
| `frontend-ui-engineering` | 组件架构、响应式设计、WCAG 2.1 AA |
| `context-engineering` | 优化 AI 上下文管理，提升多轮对话质量 |

### 3.2 具体操作步骤

**方法 A：从 GitHub 下载后手动导入**

1. 访问 https://github.com/addyosmani/agent-skills/tree/main/skills
2. 下载所需技能的 `SKILL.md` 文件
3. 放入 `.trae/skills/{skill_name}/SKILL.md`
4. 重启 Trae 或刷新技能列表

**方法 B：Trae 设置面板导入**

1. 设置 > 技能与命令 > 创建 > 项目技能
2. 上传 `SKILL.md` 文件
3. Trae 自动解析，点击确认

**方法 C：对话一键生成（变通方案）**

在 SOLO 模式中口述需求（如"帮我创建一个 spec-driven-development 技能，遵循先写 PRD 再编码的原则……"），让 AI 自动生成同款技能。

### 3.3 目录结构示例

```
.trae/
├── skills/
│   ├── spec-driven-development/
│   │   └── SKILL.md
│   ├── test-driven-development/
│   │   └── SKILL.md
│   ├── planning-and-task-breakdown/
│   │   └── SKILL.md
│   ├── frontend-ui-engineering/
│   │   └── SKILL.md
│   └── context-engineering/
│       └── SKILL.md
└── skill-config.json
```

---

## 四、两种调用方式

| 方式 | 说明 |
|------|------|
| **自动匹配** | Trae 根据对话上下文自动激活对应技能，无需手动指定 |
| **手动指定** | 在 Prompt 中明确写"请使用 `spec-driven-development` 技能"，精准锁定输出标准 |

---

## 五、相关笔记导航

- **前置：** [[Agent Skills - addyosmani 工程技能包]] — 技能包的完整体系与技能清单
- **向上：** [[AI上下文-v4]] — AI 工作上下文总配置
- 📂 **配置指南/** — 工具与环境配置笔记目录

---

*内容由AI辅助生成，人工审核*
*（内容由AI生成，仅供参考）*
