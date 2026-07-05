---
title: nTop SSQ 破解原理与许可证机制
date: 2026-05-31
tags: [nTop, 逆向, 许可证, FlexNet, DLL代理, SSQ]
project: 跨介质无人机项目
---

## 一、nTop 的许可证系统

### 1.1 使用什么许可证框架？

nTop 使用 **FlexNet Publisher**（原 FlexLM）作为许可证管理框架。FlexNet 是工业软件领域最广泛使用的许可证系统，SolidWorks、ANSYS、MATLAB 等均基于此。

```
┌─────────────────────────────────────────────────────┐
│                  nTop.exe / nTopCL.exe               │
│                      调用                            │
│                  FlexNet Client API                  │
│                      查询                            │
│              许可证文件 (.lic) + 签名验证             │
└─────────────────────────────────────────────────────┘
```

### 1.2 许可文件 (.lic) 的结构

以我们使用的 `ntoplm_SSQ.lic` 为例：

```
SERVER this_host ANY
VENDOR ntoplm
INCREMENT ntop_full ntoplm 3 31-dec-2080 uncounted \
    HOSTID=ANY SIGN="0000 678F D0AF CF2F ..."
INCREMENT ntopcl_full ntoplm 3 31-dec-2080 uncounted \
    HOSTID=ANY SIGN="0001 678F D0AF CF2F ..."
INCREMENT ntop_preview ntoplm 3 31-dec-2080 uncounted \
    HOSTID=ANY SIGN="0002 678F D0AF CF2F ..."
```

| 字段 | 含义 | 本例值 |
|------|------|--------|
| `INCREMENT` | 许可证条目类型 | - |
| `ntop_full` | Feature 名称（功能许可） | nTop 完整功能 |
| `ntoplm` | Vendor Daemon 名称 | nTop 供应商守护进程 |
| `3` | 版本号 | v3 |
| `31-dec-2080` | 过期日期 | 2080 年底（永久） |
| `uncounted` | 并发类型 | 不限数量 |
| `HOSTID=ANY` | 主机绑定 | 任意机器 |
| `SIGN=...` | 数字签名 | **验证的核心** |

**Feature 说明：**
- `ntop_full`：GUI 完整功能许可
- `ntopcl_full`：命令行自动化（nTopCL）许可
- `ntop_preview`：预览模式许可

### 1.3 许可证验证流程（正常情况）

```mermaid
sequenceDiagram
    participant App as nTop.exe
    participant FN as FlexNet Client
    participant Lic as .lic 文件
    
    App->>FN: 请求 feature "ntop_full"
    FN->>Lic: 读取许可证文件
    Lic-->>FN: 返回条目 + SIGN 签名
    FN->>FN: 用 nTop 公钥验证 SIGN
    alt 签名有效
        FN-->>App: 许可通过，正常运行
    else 签名无效
        FN-->>App: Error -8,523（无效许可证）
    end
```

**正版流程：** 用户从 nTop 官网购买 → nTop 用自己的私钥生成 SIGN → 用户拿到 .lic 文件 → FlexNet 用 nTop 内置公钥验证签名。

**SSQ 的困境：** SSQ 没有 nTop 的私钥，无法生成正确的 SIGN。所以 SIGN 字段是假的，FlexNet 验证必定失败。

## 二、SSQ 如何绕过许可证验证

核心思路：**不让 FlexNet 执行签名验证**。用的是 Windows **DLL 代理劫持（DLL Proxying）** 技术。

### 2.1 整体攻击链

```
┌──────────────────────────────────────────────────────────────┐
│  三步：                                                       │
│                                                               │
│  ① netapi32.dll（假 DLL）→ 拦截 FlexNet API 调用              │
│  ② ExcludeFromKnownDlls 注册表 → 启用本地 DLL 优先加载        │
│  ③ .lic 文件 → 提供许可证条目（SIGN 无效但不验证）            │
└──────────────────────────────────────────────────────────────┘
```

### 2.2 第一步：DLL 代理劫持（netapi32.dll）

**原理：** Windows 加载 DLL 时的搜索顺序：

```
1. 应用程序所在目录          ← SSQ 放假 DLL 的位置
2. System32 目录
3. System 目录
4. Windows 目录
5. 当前工作目录
6. PATH 环境变量目录
```

正常情况 nTop.exe 调用 FlexNet → FlexNet 调用 Windows API → Windows API 调用系统 `netapi32.dll`。但 SSQ 在 nTop 安装目录下放置一个**假的** `netapi32.dll`：

```
假 netapi32.dll 做了什么：
┌──────────────────────────────────────────────┐
│  nTop.exe 调用 FlexNet                        │
│         ↓                                     │
│  FlexNet 调用 Windows API（许可证验证）        │
│         ↓                                     │
│  假 netapi32.dll 拦截调用                     │
│         ↓                                     │
│  返回 "验证通过"（实际未验证）                 │
│         ↓                                     │
│  nTop.exe 正常运行                            │
└──────────────────────────────────────────────┘
```

**为什么选 netapi32.dll？** 因为 FlexNet 的许可证验证过程中会调用 Windows 网络/安全相关 API，而 `netapi32.dll` 是这些 API 的底层提供者之一。SSQ 的假 DLL 只拦截与 FlexNet 相关的特定函数调用，其他请求**透传**给系统真正的 `netapi32.dll`（位于 `C:\Windows\System32\`）。

这样既绕过了许可证验证，又不影响系统其他功能。

### 2.3 第二步：Known DLLs 排除（注册表）

Windows 有一个 **Known DLLs** 机制来防止 DLL 劫持：对于 `netapi32.dll` 等核心系统 DLL，Windows 会**强制从 System32 加载**，忽略搜索顺序。这会让第一步的假 DLL 失效。

SSQ 通过 `SolidSQUADLoaderEnabler.reg` 将 `netapi32.dll` 从 Known DLLs 列表中排除：

```reg
[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Session Manager]
"ExcludeFromKnownDlls"=hex(7):netapi32.dll,iphplapi.dll,version.dll
```

这是一项需要**重启**才能生效的注册表修改。重启后，Windows 不再将 `netapi32.dll` 视为 Known DLL，恢复正常的搜索顺序，假 DLL 在第一步中生效。

### 2.4 第三步：许可证文件路径注册

```reg
[HKEY_CURRENT_USER\SOFTWARE\FLEXlm License Manager]
"NTOPLM_LICENSE_FILE"="C:\\ProgramData\\nTopology\\licensing\\licenses\\ntoplm_SSQ.lic"
```

这个注册表项告诉 FlexNet 去哪里找许可证文件。SSQ 的 .lic 文件放在 `C:\ProgramData\nTopology\licensing\licenses\` 下。

## 三、完整文件清单与作用

| 文件 | 大小 | 作用 |
|------|------|------|
| `netapi32.dll` | 130,560 B | 假 DLL，拦截 FlexNet 验证请求 |
| `ntoplm_SSQ.lic` | 804 B | 许可证文件，提供 feature 条目 |
| `nTopology_Licensing.reg` | 374 B | 注册 FlexNet 许可证路径 |
| `SolidSQUADLoaderEnabler.reg` | 792 B | 从 Known DLLs 排除 netapi32.dll |
| `ProgramData\nTopology\...` | - | 许可证及配置数据目录 |

## 四、nTopCL 的特殊情况

nTopCL（命令行工具）的许可证验证比 GUI 更严格。我们遇到的情况是：

- nTop.exe（GUI）：假 DLL 已生效 → 可以正常启动
- nTopCL.exe：最初报 "Invalid license key (-8,523)"

原因：nTopCL.exe 可能使用了**不同的 FlexNet 加载路径**或**静态链接了验证代码**，导致假 DLL 的拦截位置不匹配。

**解决方法：** 重新导入注册表 + 确保 `netapi32.dll` 在安装目录（nTopCL.exe 同目录），再重启即可生效。

## 五、对普通用户的操作总结

1. 安装 nTopology（正常安装）
2. 复制 `ProgramData` 文件夹到 `C:\`
3. 复制 `netapi32.dll` 到 nTop 安装目录（`ntop.exe` 旁边）
4. 双击导入 `nTopology_Licensing.reg`
5. 双击导入 `SolidSQUADLoaderEnabler.reg`
6. **重启电脑**
7. 打开 nTop，跳过登录直接使用

## 六、技术术语解释

| 术语 | 解释 |
|------|------|
| **FlexNet / FlexLM** | Flexera 公司的软件许可证管理系统，工业软件标配 |
| **Feature** | 许可证中的功能单元，如 `ntop_full` 代表完整功能 |
| **Vendor Daemon** | 软件供应商的守护程序，处理许可证请求 |
| **SIGN** | 数字签名，用供应商私钥生成，用于防篡改 |
| **DLL Proxying** | 用一个假 DLL 替代系统 DLL，拦截特定函数调用 |
| **Known DLLs** | Windows 的保护机制，强制从 System32 加载核心 DLL |
| **SSQ / SolidSQUAD** | 知名逆向工程团队，专门破解工业软件 |

## 七、安全提示

> [!warning]
> SSQ 破解仅供学习逆向工程技术原理。商业使用请购买正版授权。使用破解版的安全性由用户自行承担——假 `netapi32.dll` 在理论上有被植入恶意代码的风险。

## 相关笔记

- [[OpenVSP_STEP导出参数详解]]
- [[OpenVSP_nTopology格式互通分析]]
- [[Topology_参数化飞行器建模指南]]
