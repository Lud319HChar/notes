---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_0c9e53766a6411f1aa625254006c9bbf
    ReservedCode1: teTtaKqUd+3Gp0HIHa8dun9mEULv4pOZ0SVRVdstACgJstoFlOpASDhAzyeLT2Re+19oShEnF4Fax56mDV2y4n3uOqxZSusgJ8TXjmr6YWX6wud7zngXiWgs2CuQ9QBbluCMYUdADIYLKxm6RwTxiT9SRbzUVmgi6BbUW5FRM7SRRrR4YYpMlxh6XQ8=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_0c9e53766a6411f1aa625254006c9bbf
    ReservedCode2: teTtaKqUd+3Gp0HIHa8dun9mEULv4pOZ0SVRVdstACgJstoFlOpASDhAzyeLT2Re+19oShEnF4Fax56mDV2y4n3uOqxZSusgJ8TXjmr6YWX6wud7zngXiWgs2CuQ9QBbluCMYUdADIYLKxm6RwTxiT9SRbzUVmgi6BbUW5FRM7SRRrR4YYpMlxh6XQ8=
---



# Rime 与 oh-my-rime — 开源跨平台输入法方案

> Rime 是 BSD-3-Clause 协议的开源输入法算法框架，oh-my-rime 是其预配置套件。唯一同时满足「开源 + 跨三平台 + 五笔 + 多语言符号 + 零网络/零遥测」的输入法方案。

---

## 基本信息

| 项目 | Rime | oh-my-rime |
|------|------|------------|
| 全称 | Rime 中州韻輸入法引擎 | oh-my-rime 薄荷输入法 |
| 定位 | 输入法算法框架 | Rime 预配置套件 |
| 开源协议 | BSD-3-Clause | GPL-3.0 |
| 仓库 | [github.com/rime](https://github.com/rime) | [github.com/Mintimate/oh-my-rime](https://github.com/Mintimate/oh-my-rime) |
| 官网 | [rime.im](https://rime.im/) | [mintimate.cn](https://www.mintimate.cn) |
| 语言 | C++ (librime 核心) + YAML (配置) | YAML (配置方案) |
| Stars | 30k+（累计各仓库） | 2k+ |

---

## 第一性原理分析

输入法的本质是**按键序列 → Unicode 码点的状态机**。

| 维度 | 商业输入法（搜狗等） | Rime |
|------|---------------------|------|
| 核心算法 | 拼音转汉字 + 云词库 | 拼音转汉字（本地词典 + 句式模型） |
| 白痴指数 | ≈100（云词库/广告/皮肤/游戏中心/新闻弹窗全属多余） | 0（仅做按键→码点转换） |
| 网络依赖 | 是（云词库、云联想） | 否（完全离线） |
| 隐私风险 | 高（键盘输入可被上传） | 无（零网络连接） |

**五步算法评估**：
1. 质疑需求 → 输入法只需要把按键映射为文字，其余全部多余
2. 删除多余 → 云词库、广告、皮肤商店、游戏中心全部砍掉
3. 优化 → 本地词库 + 句式模型已足够日常输入
4. 加速 → 纯 C++ 引擎，启动极快
5. 自动化 → YAML 配置可版本控制，一键部署三端

---

## 架构：一份引擎 + 三端前端 + 统一配置

```
┌─────────────────────────────────────┐
│         librime (C++ 核心引擎)        │
│  拼音/双拼/五笔/注音/方言… 输入方案    │
└─────────────────────────────────────┘
          │          │          │
    ┌─────┘    ┌─────┘    └─────┐
    ▼          ▼                ▼
 小狼毫      鼠鬚管          ibus-rime
(Windows)   (macOS)         (Linux)
```

- **同一套 YAML 配置**可在三端**完全复用**
- 配置文件通过 Git 或云盘同步（`sync_dir`）
- 部署新机器：装前端 → clone oh-my-rime → 重新部署，5 分钟完成

---

## 输入方案一览

| 方案 | 说明 |
|------|------|
| 薄荷拼音 (rime_mint) | 全拼主方案，词库丰富 |
| 小鹤双拼 (double_pinyin_flypy) | 双拼输入 |
| 五笔98 (wubi98_mint) | 五笔98版 |
| 五笔86 (wubi86_jidian) | 五笔86版 |
| 地球拼音 (terra_pinyin) | 带声调拼音 |
| 九宫格 (t9) | 手机九宫格键盘 |
| 自然码/搜狗/紫光双拼 | 可选启用 |

---

## 符号输入（oh-my-rime 特色）

通过 `/` 前缀快捷输入各类符号：

| 指令 | 输出 |
|------|------|
| `/xl` | 希腊字母 αβγδεζηθικλμνξοπρστυφχψω |
| `/sx` | 数学符号 ∀∃∅∈∉⊂⊃∪∩∫∑∏∞∂∇… |
| `/ey` | 俄语字母 абвгд… |
| `/jm` | 日文平假名 あいうえお… |
| `/pjm` | 日文片假名 アイウエオ… |
| `/fuhao` | 各类标点符号 |

---

## 对比：同类开源输入法

| 方案 | 开源 | 跨平台 | 五笔 | 多语言 | 零网络 | 结论 |
|------|:---:|:---:|:---:|:---:|:---:|------|
| **Rime + oh-my-rime** | ✅ | ✅ | ✅ | ✅ | ✅ | 唯一全满足 |
| Cassotis IME（言泉） | ✅ | ❌ | ❌ | ❌ | ✅ | 仅拼音，仅 Windows |
| Fcitx5 | ✅ | △ | ✅ | ✅ | ✅ | Linux 首选，Windows 体验差 |
| IBus | ✅ | ❌ | ✅ | ❌ | ✅ | 仅 Linux |
| Mozc | ✅ | ❌ | ❌ | 日语 | ✅ | 仅日语 |

---

## 隐私安全评估

- **零网络连接**：Rime 核心不发起任何网络请求
- **零数据收集**：无遥测、无使用统计、无云服务
- **代码可审计**：BSD-3-Clause / GPL-3.0 协议，源码完全公开
- **本地词库**：所有词库和句式模型存储在本地

> 符合用户隐私标准：开源可审计、本地运行、零网络连接。

---

## 相关笔记

- 部署教程：[[配置指南/Rime输入法配置|Rime 输入法配置指南]]
- 向上：[[开源项目or优秀工具/awesome MOC|awesome 精选清单]]
- 分类：[[开源项目or优秀工具/awesome/awesome-工具与效率|awesome-工具与效率]]
- 安全参照：[[配置指南/开源项目安全评估|开源项目安全评估]]
- 隐私标准：[[用户偏好与AI行为约定|用户偏好与隐私标准]]

---

*（内容由 AI 辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
