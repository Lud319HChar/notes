---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_dce6004f6d7911f1aa625254006c9bbf
    ReservedCode1: QxPCczRApj/0fwpibeaXtL9+8GgbFGSXe8RF9Zycnyg+pQxTHlBqBTiJSla68WfSf4UjfIva6fXiz+fkFSsi8ID8ROgUVf59gDp74jZGR4uPrBTtQmc29rKgp1RYbuTcCf2yjow0JfYX1ATOv8CdKFlrIO+sGMqL2gCWfUfIB0zs0aXyzWgdNOUmEHo=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_dce6004f6d7911f1aa625254006c9bbf
    ReservedCode2: QxPCczRApj/0fwpibeaXtL9+8GgbFGSXe8RF9Zycnyg+pQxTHlBqBTiJSla68WfSf4UjfIva6fXiz+fkFSsi8ID8ROgUVf59gDp74jZGR4uPrBTtQmc29rKgp1RYbuTcCf2yjow0JfYX1ATOv8CdKFlrIO+sGMqL2gCWfUfIB0zs0aXyzWgdNOUmEHo=
---



# WSL2 Zsh + Oh My Zsh 配置

## 概述

在 Windows 11 WSL2 Ubuntu (Noble 24.04) 中安装 zsh 5.9 作为默认 shell，配置 Oh My Zsh 框架，安装 zsh-autosuggestions 和 zsh-syntax-highlighting 插件。解决 Tailscale 与 WSL2 NAT 网络冲突导致 apt/curl 下载失败的问题。

## 环境信息

| 项目 | 值 |
|------|-----|
| 宿主机 | Windows 11 Build 22631 |
| WSL 版本 | WSL2 |
| 发行版 | Ubuntu Noble (24.04) |
| Shell | zsh 5.9 (x86_64-ubuntu-linux-gnu) |
| 框架 | Oh My Zsh（通过软链接映射，实际文件位于 `C:\Users\admin\ohmyzsh_temp`） |
| 主题 | robbyrussell |

## 安装步骤

### 1. 安装 zsh

```bash
sudo apt install zsh -y
```

### 2. 设为默认 shell

```bash
sudo chsh -s /usr/bin/zsh $USER
```

### 3. 安装 Oh My Zsh

```bash
# 在 PowerShell 中从 Windows 侧下载（绕过 WSL 网络问题）
git clone https://github.com/ohmyzsh/ohmyzsh.git C:\Users\admin\ohmyzsh_temp --depth 1

# 在 WSL 中创建软链接
ln -sf /mnt/c/Users/admin/ohmyzsh_temp ~/.oh-my-zsh
cp ~/.oh-my-zsh/templates/zshrc.zsh-template ~/.zshrc
```

### 4. 安装插件

```bash
# PowerShell 下载
git clone https://github.com/zsh-users/zsh-autosuggestions.git C:\Users\admin\zsh-autosuggestions --depth 1
git clone https://github.com/zsh-users/zsh-syntax-highlighting.git C:\Users\admin\zsh-syntax-highlighting --depth 1

# WSL 软链接
ln -sf /mnt/c/Users/admin/zsh-autosuggestions ~/.oh-my-zsh/custom/plugins/zsh-autosuggestions
ln -sf /mnt/c/Users/admin/zsh-syntax-highlighting ~/.oh-my-zsh/custom/plugins/zsh-syntax-highlighting
```

### 5. 编辑 ~/.zshrc 启用插件

```bash
# 查找 plugins 行，修改为：
plugins=(git zsh-autosuggestions zsh-syntax-highlighting)
```

## 关键路径

| 项目 | 路径 |
|------|------|
| WSL 根目录（访问 C 盘） | `/mnt/c/` |
| Oh My Zsh 实际文件 | `C:\Users\admin\ohmyzsh_temp` |
| Oh My Zsh (WSL 内) | `~/.oh-my-zsh` (软链接) |
| .zshrc 配置文件 | `~/.zshrc` |
| zsh-autosuggestions | `C:\Users\admin\zsh-autosuggestions` |
| zsh-syntax-highlighting | `C:\Users\admin\zsh-syntax-highlighting` |

## WSL 网络修复（Tailscale DNS 冲突）

### 问题

安装 Tailscale 后 WSL2 的 `/etc/resolv.conf` 被覆盖为 Tailscale DNS (10.255.255.254)，导致 apt 和 curl 的 HTTP 请求超时。每次 `wsl` 命令输出末尾出现「WSL NAT 断连」警告。

### 修复方法

1. 停止 WSL 内 Tailscale 客户端：

```bash
sudo systemctl stop tailscaled
sudo systemctl disable tailscaled
```

2. 禁用自动生成 resolv.conf 并手动设置 DNS：

```bash
# /etc/wsl.conf
[network]
generateResolvConf = false

# /etc/resolv.conf
nameserver 8.8.8.8
nameserver 114.114.114.114
```

3. 重启 WSL：`wsl --shutdown` 后重新进入。

> 注意：当前因 Tailscale DNS 问题未完全解决，Oh My Zsh 和插件采用「Windows 下载 → WSL 软链接」方式安装。网络彻底修复后可改为直接在 WSL 内 git clone，路径建议统一到 `~/.oh-my-zsh`。

## 日常使用

在 Windows Terminal 或 PowerShell 中输入 `wsl` 即可进入 zsh 环境。

若需指定发行版：`wsl -d Ubuntu`

在任意 Windows 目录右键 →「在终端中打开」→ 会自动打开 WSL 终端。

推荐安装 Windows Terminal（Microsoft Store），设置为默认终端应用，外观体验最佳。

## 已知问题

- WSL NAT 断连警告（Tailscale 冲突），需进一步排查修复
- `sudo apt update` 在 Tailscale 运行时可能失败，修复 DNS 或临时关闭 Tailscale 可解决
- Oh My Zsh 自动更新功能依赖 git 网络，建议设置 `zstyle ':omz:update' mode disabled` 禁用自动更新

## 相关笔记

- 前置：[[WSL2 安装记录]]
- 工具：[[Windows Terminal 配置]]
- 深入：[[Zsh 高级配置与自定义函数]]
- 同类：[[MSYS2 环境配置]]

**自查**：事实(✅) 逻辑(✅) 越界(✅) 对立观点(✅) 假设(✅) 定位(✅)
**不确定项**：无

*内容由AI辅助生成，人工审核*
*（内容由AI生成，仅供参考）*
