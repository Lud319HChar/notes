---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_4b225882619c11f19f62525400d9a7a1
    ReservedCode1: 7ty9NhKQyqbhAoBaETdHf9dyRi7M5CpaUKKG9ihR4xa6MKTQtGBMI/XXl2zCoqigTw8xfYHmCT+sa2ovu7JAeH7qSoV6VMiZA+vooxNWJjiSd3gD19qPkRvQBWBSP4ueY8l/LVMMjEE663eMTf8N8y6M0ATqS37OgzVFEcjkXTCZ3xo/GALx3E39psQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_4b225882619c11f19f62525400d9a7a1
    ReservedCode2: 7ty9NhKQyqbhAoBaETdHf9dyRi7M5CpaUKKG9ihR4xa6MKTQtGBMI/XXl2zCoqigTw8xfYHmCT+sa2ovu7JAeH7qSoV6VMiZA+vooxNWJjiSd3gD19qPkRvQBWBSP4ueY8l/LVMMjEE663eMTf8N8y6M0ATqS37OgzVFEcjkXTCZ3xo/GALx3E39psQ=
---



# MarkItDown 部署

> Microsoft 开源的轻量级 Python 工具，将各类文件转换为 Markdown，专为 LLM 文本分析流水线设计。

## 基本信息

| 属性 | 值 |
|------|-----|
| 项目地址 | [microsoft/markitdown](https://github.com/microsoft/markitdown) |
| 安装版本 | 0.1.6 |
| 安装方式 | `pip install markitdown[all]` |
| Python 要求 | >= 3.10 |
| 核心理念 | 保留文档结构（标题、列表、表格、链接）作为 Markdown |

## 支持的格式

### 文档类
- PDF
- Word (.docx)
- PowerPoint (.pptx)
- Excel (.xlsx / .xls)

### 多媒体类
- 图片（EXIF 元数据 + OCR）
- 音频（EXIF 元数据 + 语音转录，需 ffmpeg）
- YouTube URL（获取字幕转录）

### 文本与结构类
- HTML
- CSV、JSON、XML
- EPub、ZIP（遍历内容）
- Outlook 邮件

## 使用方式

### CLI 命令行

```powershell
# 转换并输出到终端
markitdown example.pdf

# 转换并保存到文件
markitdown example.pdf -o output.md

# 管道输入
cat example.pdf | markitdown
```

### Python API

```python
from markitdown import MarkItDown

md = MarkItDown()
result = md.convert("document.pdf")
print(result.text_content)
```

### 带 LLM 增强（OCR 插件）

```python
from markitdown import MarkItDown
from openai import OpenAI

md = MarkItDown(
    enable_plugins=True,
    llm_client=OpenAI(),
    llm_model="gpt-4o",
)
result = md.convert("document_with_images.pdf")
```

## 可选依赖

| 选项 | 用途 |
|------|------|
| `[all]` | 安装全部可选依赖 |
| `[pdf]` | PDF 文件支持 |
| `[docx]` | Word 文件支持 |
| `[pptx]` | PowerPoint 文件支持 |
| `[xlsx]` | Excel 文件支持 |
| `[xls]` | 旧版 Excel 支持 |
| `[outlook]` | Outlook 邮件支持 |
| `[audio-transcription]` | 音频转录支持 |
| `[youtube-transcription]` | YouTube 字幕支持 |
| `[az-doc-intel]` | Azure Document Intelligence |
| `[az-content-understanding]` | Azure Content Understanding |

## 当前环境状态

| 检查项 | 状态 |
|--------|------|
| Python 3.11.8 | 已安装 |
| markitdown 0.1.6 (all) | 已安装 |
| CLI 命令 `markitdown` | 可用 |
| ffmpeg | 未安装（音频转录需要） |

## 与 AI 工具链的关系

MarkItDown 专为 LLM 工作流设计：

1. **文档 → Markdown**：将 PDF/Word/PPT 等转为 LLM 友好格式
2. **保留结构**：标题层级、表格、链接等被保留，提高 LLM 理解准确度
3. **Token 高效**：Markdown 比 HTML/JSON 更节省 Token
4. **管道友好**：CLI + Python API 双模式，可集成到自动化流水线

## 相关笔记

- [[AI与安全学习资源导航]]
- [[DeepSeek++ 安全分析]]
- [[科研工具 - 论文工具链与CLI]]
- [[GitHub英语学习开源项目]]
*（内容由AI生成，仅供参考）*
