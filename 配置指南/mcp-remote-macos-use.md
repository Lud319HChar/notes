---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_7806a1c961a011f1800a5254002afed2
    ReservedCode1: jIA8MRTomKMYQXjiAAOyrIDbZfXuhGzTHwpUvBc+WCd5ds+SYqEFpW5UlYVEw2HR5NOhViDgFtIZLZucmZzQBWTJm9nbR8y7y9EksjnPFhvGzHnALCUdhUeIeyvjoeeOZBa2Y/nJ+3G7Seni6dajKeKHRFlqc1dCfT0TDrXqhm+9ZyDj4iD0e139Ei8=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_7806a1c961a011f1800a5254002afed2
    ReservedCode2: jIA8MRTomKMYQXjiAAOyrIDbZfXuhGzTHwpUvBc+WCd5ds+SYqEFpW5UlYVEw2HR5NOhViDgFtIZLZucmZzQBWTJm9nbR8y7y9EksjnPFhvGzHnALCUdhUeIeyvjoeeOZBa2Y/nJ+3G7Seni6dajKeKHRFlqc1dCfT0TDrXqhm+9ZyDj4iD0e139Ei8=
---



# mcp-remote-macos-use

> 首个开源的 MCP 服务器，让 AI 完全遥控远程 macOS 系统。OpenAI Operator 的直接开源替代品。

## 基本信息

| 属性 | 值 |
|------|-----|
| 项目地址 | [baryhuang/mcp-remote-macos-use](https://github.com/baryhuang/mcp-remote-macos-use) |
| 语言 | Python |
| 部署方式 | Docker |
| 许可 | 开源 |

## 定位

一个 MCP 服务器，通过 **Apple Remote Desktop 协议**（VNC）让 AI（Claude Desktop 等 MCP 客户端）完全控制远程 macOS 电脑。目标 Mac **无需安装任何软件**，只需开启系统自带的屏幕共享。

## 核心优势

| 特性 | 说明 |
|------|------|
| 零 API 额外成本 | 用已有 Claude Pro 订阅，屏幕处理不收费 |
| 零目标机安装 | 目标 Mac 只开屏幕共享，无需 agent |
| 全版本兼容 | 支持所有 macOS 版本 |
| Docker 一键部署 | 一行命令，无需配 Python 环境 |
| WebRTC 实时画面 | 通过 LiveKit 实现低延迟屏幕共享 |
| 开放架构 | 兼容任何 MCP 客户端（OpenAI / Anthropic / 任意 LLM） |

## MCP 工具清单（8 个）

| 工具 | 功能 |
|------|------|
| `remote_macos_get_screen` | 截取远程桌面 |
| `remote_macos_send_keys` | 发送键盘输入 |
| `remote_macos_send_mouse` | 移动鼠标到指定坐标 |
| `remote_macos_mouse_click` | 鼠标单击 |
| `remote_macos_mouse_double_click` | 鼠标双击 |
| `remote_macos_mouse_scroll` | 滚轮滚动 |
| `remote_macos_open_application` | 打开/激活应用，返回 PID |
| `remote_macos_mouse_drag_n_drop` | 拖拽操作 |

所有工具自动处理不同分辨率间的坐标缩放。

## 适用场景

- AI 招聘官：自动筛选简历、发送面试通知（Mail App）
- AI 运营：LinkedIn / Twitter 自动关注、点赞、评论
- 社交媒体自动化：研究并发布 Twitter 推文
- 视频创作：用 CapCut 自动创建短视频
- 任意 macOS 桌面任务的 AI 自动化

## 部署步骤

### 1. 目标 Mac 开启屏幕共享

系统设置 → 通用 → 共享 → 开启「屏幕共享」

### 2. Claude Desktop 配置

编辑 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "remote-macos-use": {
      "command": "docker",
      "args": [
        "run", "-i",
        "-e", "MACOS_USERNAME=macOS用户名",
        "-e", "MACOS_PASSWORD=macOS密码",
        "-e", "MACOS_HOST=目标Mac的IP或主机名",
        "--rm",
        "buryhuang/mcp-remote-macos-use:latest"
      ]
    }
  }
}
```

### 3. 重启 Claude Desktop 生效

### 从源码构建（可选）

```bash
git clone https://github.com/baryhuang/mcp-remote-macos-use.git
cd mcp-remote-macos-use
docker build -t mcp-remote-macos-use .
```

## 技术栈

| 技术 | 用途 |
|------|------|
| Python | 核心控制逻辑 |
| Docker | 容器化部署 |
| Apple Remote Desktop Protocol 30 (VNC) | 屏幕传输与输入 |
| LiveKit (WebRTC) | 低延迟实时画面（可选） |

## 安全提醒

- 仅支持 Apple 认证协议 30（DH 512-bit），建议在**内网或 VPN** 中使用
- 只连接信任且拥有权限的 Mac

## 相关笔记

- [[MCP协议]]
- [[MarkItDown部署]]
- [[AI与安全学习资源导航]]
*（内容由AI生成，仅供参考）*
