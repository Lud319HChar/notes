---
title: PDFMathTranslate (pdf2zh)
tags: [开源工�? PDF翻译, 科学论文, 文档处理, Python工具]
category: 开源项目or优秀工具
status: mature
created: 2026-06-15
aliases: [pdf2zh, PDF翻译工具, PDF数学翻译]
---

# PDFMathTranslate (pdf2zh)

> 基于 AI �?PDF 科学论文全文翻译工具，完整保留原始排版和数学公式�?
- **仓库**�?https://github.com/PDFMathTranslate/PDFMathTranslate>
- **版本**：v1.9.11
- **CLI 命令**：`pdf2zh`
- **许可�?*：开�?
---

## 一、核心功�?
| 能力 | 说明 |
|------|------|
| **排版保留** | 翻译�?PDF 保持与原文档一致的段落、图表、公式布局 |
| **公式保留** | 数学公式不翻译，原样保留 |
| **双语输出** | 默认生成单语翻译 + 双语对照两份 PDF |
| **翻译服务** | 支持 Google（默认）、DeepL、Ollama、OpenAI �?|
| **多种入口** | CLI / GUI / MCP / Docker / Zotero 插件 |

### 翻译模式

- `fast`（默认，v1）：快速翻译，适用于大多数场景
- `precise`（v2，实验性）：隔离环境运行，需 pdf2zh_next 子模�?
---

## 二、安�?
### 环境要求

- Python **3.11 ~ 3.12**

### pip 安装

```powershell
pip install pdf2zh
```

### uv 安装（推荐）

```powershell
pip install uv
uv tool install --python 3.12 pdf2zh
```

### 网络问题

国内用户下载 AI 模型（`wybxc/DocLayout-YOLO-DocStructBench-onnx`）可能失败，设置镜像�?
```powershell
$env:HF_ENDPOINT = "https://hf-mirror.com"
```

---

## 三、使用示�?
### 基础翻译

```powershell
# 翻译英文 PDF，生成双语文档（默认 Google 翻译�?pdf2zh input.pdf
```

生成文件�?- `input-mono.pdf` �?纯译�?- `input-dual.pdf` �?双语对照

### 指定语言和翻译服�?
```powershell
pdf2zh input.pdf -li en -lo zh -s deepl -o output/
```

| 选项 | 含义 |
|------|------|
| `-li en` | 源语言：英�?|
| `-lo zh` | 目标语言：中�?|
| `-s deepl` | 翻译服务：DeepL |
| `-o output/` | 输出目录 |

### 启动 GUI

```powershell
pdf2zh -i
```

浏览器自动打开 Gradio WebUI�?
### 批量翻译

```powershell
pdf2zh --dir /path/to/papers/
```

---

## 四、常用选项速查

| 选项 | 功能 | 示例 |
|------|------|------|
| `-p` | 部分页面翻译 | `pdf2zh input.pdf -p 1-5` |
| `-t` | 多线�?| `pdf2zh input.pdf -t 4` |
| `-o` | 输出目录 | `pdf2zh input.pdf -o output/` |
| `-li` / `-lo` | �?目标语言 | `-li en -lo zh` |
| `-s` | 翻译服务 | `-s google` / `-s deepl` / `-s openai` |
| `--compatible` | 兼容模式 | `pdf2zh input.pdf --compatible` |
| `--ignore-cache` | 忽略翻译缓存 | `pdf2zh input.pdf --ignore-cache` |
| `--mode precise` | v2 精确模式 | `pdf2zh --mode precise input.pdf` |
| `--config` | 配置文件 | `pdf2zh --config config.json` |

---

## 五、部署方�?
| 方式 | 说明 |
|------|------|
| **CLI** | `pip install pdf2zh`，命令行使用 |
| **GUI** | `pdf2zh -i`，Gradio WebUI |
| **Docker** | `docker pull byaidu/pdf2zh` �?`docker run -d -p 7860:7860 byaidu/pdf2zh` |
| **MCP** | �?AI Agent 调用 |
| **Zotero 插件** | [zotero-pdf2zh](https://github.com/guaguastandup/zotero-pdf2zh) |
| **Windows 免安�?* | 下载 `pdf2zh-*-win64.zip` 解压运行 |

---

## 六、相关笔�?
- [[MinerU]] �?高精度文档解析引擎，互补工具
- [[awesome MOC]] �?awesome 清单索引

---

## 七、标�?
#开源工�?#PDF翻译 #pdf2zh #科学论文 #Python
