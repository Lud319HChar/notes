---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_09b35f826a6411f1aa625254006c9bbf
    ReservedCode1: lyEmL84yYEkfadfSbOBzXpfjc/j8nHijznXJUYSCIMA5rUFxMMrcHLD6ZpaUlrYHF0Vwx5X7ePuzhXoTv1nfHjAiZGDk22LYMRVneJ5fgWeYvjDcmliDPhqvOfMJYDmOODnMIYedMcwXRqnCt0FLnzeffVlOv7pBTSUafHW+C3+VtTn9B+DRx2Kh6Pk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_09b35f826a6411f1aa625254006c9bbf
    ReservedCode2: lyEmL84yYEkfadfSbOBzXpfjc/j8nHijznXJUYSCIMA5rUFxMMrcHLD6ZpaUlrYHF0Vwx5X7ePuzhXoTv1nfHjAiZGDk22LYMRVneJ5fgWeYvjDcmliDPhqvOfMJYDmOODnMIYedMcwXRqnCt0FLnzeffVlOv7pBTSUafHW+C3+VtTn9B+DRx2Kh6Pk=
---



# Rime 输入法配置（小狼毫 + oh-my-rime）

> Rime 是开源跨平台输入法算法框架，Windows 前端为小狼毫（Weasel），搭配 oh-my-rime 薄荷配置方案即可开箱即用。零网络连接、零遥测、零数据收集。

---

## 基本信息

| 项目 | 内容 |
|------|------|
| 框架 | Rime 中州韻輸入法引擎 |
| Windows 前端 | 小狼毫（Weasel）v0.17.4 |
| 配置方案 | oh-my-rime（薄荷输入法） |
| 开源协议 | BSD-3-Clause（Rime）/ GPL-3.0（oh-my-rime） |
| 官方网址 | [rime.im](https://rime.im/) |
| Rime GitHub | [github.com/rime](https://github.com/rime) |
| oh-my-rime GitHub | [github.com/Mintimate/oh-my-rime](https://github.com/Mintimate/oh-my-rime) |
| Windows 前端下载 | [github.com/rime/weasel/releases](https://github.com/rime/weasel/releases) |

---

## 核心特点

- **完全离线**：无云词库、无遥测、无网络请求，隐私安全
- **跨平台统一配置**：同一套 YAML 配置方案在 Windows（小狼毫）/ macOS（鼠鬚管）/ Linux（ibus-rime）三端复用
- **多输入方案**：薄荷拼音、五笔98/86、双拼、九宫格，热键切换
- **丰富符号**：`/xl` 希腊字母、`/sx` 数学符号、`/ey` 俄语、`/jm` 日文假名

---

## Windows 部署步骤

### 第一步：安装小狼毫（Weasel）

1. 访问 [weasel releases](https://github.com/rime/weasel/releases)
2. 下载最新版 `.exe` 安装程序（如 `weasel-0.17.4.0-installer.exe`）
3. 运行安装程序，按默认选项完成安装
4. 切换到小狼毫输入法，系统托盘出现「中」字图标

### 第二步：部署 oh-my-rime 配置

1. 打开 [oh-my-rime GitHub](https://github.com/Mintimate/oh-my-rime)
2. 点击 **Code → Download ZIP** 下载 ZIP 包
3. 解压后全部内容复制到配置目录

**配置目录**：`C:\Users\admin\AppData\Roaming\Rime`

```
Rime/
├── default.yaml          ← 全局设置（输入方案列表、快捷键）
├── weasel.yaml            ← 前端样式配置
├── installation.yaml      ← 安装信息（可设 sync_dir 云同步）
├── rime_mint.schema.yaml  ← 薄荷拼音方案
├── wubi98_mint.schema.yaml← 五笔98方案
├── wubi86_jidian.schema.yaml← 五笔86方案
├── double_pinyin_flypy.schema.yaml← 小鹤双拼
└── ...其他方案文件
```

### 第三步：重新部署

- 右键系统托盘小狼毫图标 → **重新部署**
- 部署完成后即可使用

---

## 使用方式

| 操作 | 方式 |
|------|------|
| 切换输入法 | `Ctrl+Space` 或系统托盘切换至「小狼毫」 |
| 切换输入方案 | 按 `` ` `` 键（Backtick，Tab 上方）弹出方案选单 |
| 重新部署 | 右键托盘图标 → 重新部署 |

---

## 已启用输入方案（7 个）

| 方案 ID | 方案名称 | 说明 |
|---------|---------|------|
| rime_mint | 薄荷拼音 | 默认主方案 |
| double_pinyin_flypy | 小鹤双拼 | 双拼输入 |
| rime_mint_flypy | 薄荷拼音-小鹤双拼 | 薄荷词库 + 小鹤双拼 |
| terra_pinyin | 地球拼音-薄荷定制 | 带声调拼音 |
| wubi98_mint | 五笔98-五笔小憩 | 五笔98版 |
| wubi86_jidian | 五笔86-极点86 | 五笔86版 |
| t9 | 九宫格-全拼输入 | 九宫格键盘输入 |

---

## 符号快速输入

| 快捷方式 | 输入内容 |
|---------|---------|
| `/xl` | 希腊字母（αβγδε…） |
| `/sx` | 数学符号（∀∃∞Δ…） |
| `/ey` | 俄语字母（абвгд…） |
| `/jm` | 日文假名（あいうえお…） |
| `/pjm` | 片假名（アイウエオ…） |

---

## 三端统一配置方案

Rime 同一套 YAML 配置可在三平台共用：

| 平台 | 前端 | 配置目录 |
|------|------|----------|
| Windows | 小狼毫 (Weasel) | `%APPDATA%\Rime\` |
| macOS | 鼠鬚管 (Squirrel) | `~/Library/Rime/` |
| Linux | ibus-rime / fcitx5-rime | `~/.config/ibus/rime/` 或 `~/.local/share/fcitx5/rime/` |

**词库同步**：编辑 `installation.yaml`，设置 `sync_dir` 指向云盘同步目录（如 OneDrive），三端右键「用户资料同步」即可合并。

---

## 相关笔记

- 方案详情：[[开源项目or优秀工具/Rime与oh-my-rime|Rime 与 oh-my-rime 开源项目分析]]
- 向上：[[配置指南/配置指南_MOC|配置指南 MOC]]
- 工具：[[开源项目or优秀工具/awesome MOC|awesome 精选清单]]
- 上游：[[开源项目or优秀工具/awesome/awesome-工具与效率|awesome-工具与效率]]

---

*（内容由 AI 辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
