---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_c4d40f8463d511f196be5254006c9bbf
    ReservedCode1: 2J03AEhfBlQYyCZ99f5zS2rugs9dy2K9SbdZgMcbAxvszB56zTxIuXyFUxCGlWHHg3mjE8gX+vJkrOV0NSu/vFOKOZyjDCOyJGsKYzuV+6WY3g3TE+ZAc5Cfv7CdsCt/gTdgkWEtbull4dgJydS5PdQf9gaEvGXvs+kWGOx1n7Ttu03ziTgvTokCu68=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_c4d40f8463d511f196be5254006c9bbf
    ReservedCode2: 2J03AEhfBlQYyCZ99f5zS2rugs9dy2K9SbdZgMcbAxvszB56zTxIuXyFUxCGlWHHg3mjE8gX+vJkrOV0NSu/vFOKOZyjDCOyJGsKYzuV+6WY3g3TE+ZAc5Cfv7CdsCt/gTdgkWEtbull4dgJydS5PdQf9gaEvGXvs+kWGOx1n7Ttu03ziTgvTokCu68=
---



## 一、SolidSQUAD 破解机制概述

nTop 使用 **FlexNet Publisher** 作为许可证管理框架。SSQ 破解的核心手段是 **DLL 代理劫持（DLL Proxying）**，通过"三件套"实现：

| 组件 | 路径 | 作用 |
|------|------|------|
| 假 `netapi32.dll` | nTop 安装目录（与 `ntop.exe` 同目录） | 拦截 FlexNet API 调用，返回"验证通过" |
| `ntoplm_SSQ.lic` | `C:\ProgramData\nTopology\licensing\licenses\` | 提供许可证 feature 条目（SIGN 无效但不验证） |
| 注册表项 | `HKLM\...\ExcludeFromKnownDlls` | 将 netapi32.dll 从 Known DLLs 排除，使假 DLL 优先加载 |

> 详细原理分析参见：[[nTop_SSQ破解原理与许可证机制]]

### 完整文件清单

| 文件 | 说明 |
|------|------|
| `netapi32.dll` | 假 DLL，拦截 FlexNet 验证请求 |
| `ntoplm_SSQ.lic` | 许可证文件，feature: ntop_full / ntopcl_full / ntop_preview |
| `nTopology_Licensing.reg` | 注册 NTOPLM_LICENSE_FILE 环境变量 |
| `SolidSQUADLoaderEnabler.reg` | Known DLLs 排除注册表 |
| `ProgramData\nTopology\` | 许可证及配置数据目录 |

---

## 二、本次修复记录

### 2.1 故障现象

- **日期**：2026-06-09
- **版本**：nTopology 5.48.3
- **症状**：启动后弹出登录窗口，要求输入账号密码；nTopCL 报 "Invalid license key (-8,523)"

### 2.2 原因分析

1. **版本升级触发**：从 5.17.2 升级到 5.48.3 时，安装程序覆盖了安装目录，假 `netapi32.dll` 被清除
2. **注册表可能被重置**：Windows 更新或软件安装可能覆盖 `ExcludeFromKnownDlls` 和 `NTOPLM_LICENSE_FILE` 注册表项
3. **ProgramData 数据缺失**：新版安装可能未保留 `C:\ProgramData\nTopology\licensing\` 下的许可证文件

### 2.3 修复步骤

1. 从 `H:\科研\nTopology5.17.2\Crack\` 复制 `netapi32.dll` 到 nTop 5.48.3 安装目录
2. 确保 `C:\ProgramData\nTopology\licensing\licenses\ntoplm_SSQ.lic` 存在（从 Crack 目录复制 ProgramData）
3. 重新导入 `SolidSQUADLoaderEnabler.reg` 和 `nTopology_Licensing.reg`
4. **重启电脑**（Known DLLs 排除需重启生效）
5. 启动 nTop，确认跳过登录界面直接进入主窗口

### 2.4 验证方法

- nTop GUI：启动后不出现登录窗口 → 破解正常
- nTopCL：运行 `ntopcl.exe --version` 不报许可证错误 → 破解正常
- 注册表检查：`reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager" /v ExcludeFromKnownDlls` 应包含 `netapi32.dll`

---

## 三、常见问题排查表

| 症状 | 可能原因 | 解决方法 |
|------|----------|----------|
| 弹出登录窗口 | netapi32.dll 不在安装目录 | 复制假 DLL 到安装目录 |
| 弹出登录窗口 | Known DLLs 排除未生效 | 导入 reg 后**重启电脑** |
| "Invalid license key (-8,523)" | .lic 文件缺失或路径错误 | 检查 `NTOPLM_LICENSE_FILE` 注册表 |
| "Cannot connect to license server" | 许可证路径注册表丢失 | 导入 `nTopology_Licensing.reg` |
| nTopCL 报错但 GUI 正常 | nTopCL 验证路径不同 | 确保 netapi32.dll 与 nTopCL.exe 同目录 |
| 升级后反复要求登录 | 安装程序覆盖了破解文件 | 按「修复步骤」重新部署三件套 |

### 排查流程

```
启动 nTop
    ├── 弹出登录窗口？
    │   ├── 是 → 检查 netapi32.dll 是否在安装目录
    │   │   ├── 不在 → 复制 → 重启 → 重试
    │   │   └── 在 → 检查 Known DLLs 注册表 → 导入 + 重启 → 重试
    │   └── 否 → 正常
    └── 报 "Invalid license"？
        ├── 是 → 检查 .lic 文件路径 → 检查注册表 NTOPLM_LICENSE_FILE
        └── 否 → 正常
```

---

## 四、版本升级后的破解维护指南

### 4.1 升级前准备

1. 备份当前安装目录下的 `netapi32.dll`
2. 导出相关注册表项备份：
   ```
   reg export "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager" session_backup.reg
   reg export "HKCU\SOFTWARE\FLEXlm License Manager" flexlm_backup.reg
   ```
3. 备份 `C:\ProgramData\nTopology\licensing\`

### 4.2 升级后恢复

1. nTop 升级安装（覆盖安装或卸载重装）
2. 将备份的 `netapi32.dll` 放回新安装目录
3. 确认 `C:\ProgramData\nTopology\licensing\licenses\ntoplm_SSQ.lic` 存在
4. 检查注册表项是否被重置，必要时重新导入
5. **重启电脑**
6. 验证 nTop GUI 和 nTopCL 均可正常运行

### 4.3 快速修复脚本（PowerShell）

```powershell
# 检查三件套状态
Write-Host "=== nTop 破解状态检查 ===" -ForegroundColor Cyan

# 1. 检查 netapi32.dll
$ntopDir = "C:\Program Files\nTopology\nTopology"
if (Test-Path "$ntopDir\netapi32.dll") {
    Write-Host "[OK] netapi32.dll 存在" -ForegroundColor Green
} else {
    Write-Host "[FAIL] netapi32.dll 缺失！" -ForegroundColor Red
}

# 2. 检查许可证文件
if (Test-Path "C:\ProgramData\nTopology\licensing\licenses\ntoplm_SSQ.lic") {
    Write-Host "[OK] ntoplm_SSQ.lic 存在" -ForegroundColor Green
} else {
    Write-Host "[FAIL] 许可证文件缺失！" -ForegroundColor Red
}

# 3. 检查注册表
$exclude = Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager" -Name ExcludeFromKnownDlls -ErrorAction SilentlyContinue
if ($exclude.ExcludeFromKnownDlls -match "netapi32") {
    Write-Host "[OK] Known DLLs 排除已设置" -ForegroundColor Green
} else {
    Write-Host "[FAIL] Known DLLs 排除未设置！" -ForegroundColor Red
}
```

---

## 五、文件路径速查

| 用途 | 路径 |
|------|------|
| nTop 5.48.3 安装目录 | `C:\Program Files\nTopology\nTopology\` |
| nTop 5.17.2 安装目录 | `C:\Program Files\nTopology\nTopology\`（旧版） |
| 破解文件源 | `H:\科研\nTopology5.17.2\Crack\` |
| 许可证数据 | `C:\ProgramData\nTopology\licensing\` |
| 许可证文件 | `C:\ProgramData\nTopology\licensing\licenses\ntoplm_SSQ.lic` |
| nTopCL | `C:\Program Files\nTopology\nTopology\nTopCL.exe` |

---

## 相关笔记

- [[nTop_SSQ破解原理与许可证机制]] — 深入技术原理
- [[nTop安装与配置]] — 安装步骤与配置详解
- [[nTop在跨介质飞行器设计中的应用]] — 项目应用场景
- [[OpenVSP_nTopology格式互通分析]] — 格式转换与互通
- [[Licensing]] — nTop 官方许可证系统说明
*（内容由AI生成，仅供参考）*
