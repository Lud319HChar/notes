---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: 17bda3168a1e419830e66894f971f245_e6fa5aec6f3211f18dd0525400d9a7a1
    ReservedCode1: bX1B+2iS4cSrtJHmWYvUpt3NxbLy4kFixNfNzEU/CLr7X8SKjHyKBLdn+WLQO2L9pLfxT/+I/8Dpao467StPvBBZS0iVJHb076jKX1tODA4IkQtftPyooWlLvgdsbUs8u0PeiCEeH7hDdRJoGKEAo455hoxILzDtDYjWWzpPT0MZq5H9KvjBdt7PjXU=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: 17bda3168a1e419830e66894f971f245_e6fa5aec6f3211f18dd0525400d9a7a1
    ReservedCode2: bX1B+2iS4cSrtJHmWYvUpt3NxbLy4kFixNfNzEU/CLr7X8SKjHyKBLdn+WLQO2L9pLfxT/+I/8Dpao467StPvBBZS0iVJHb076jKX1tODA4IkQtftPyooWlLvgdsbUs8u0PeiCEeH7hDdRJoGKEAo455hoxILzDtDYjWWzpPT0MZq5H9KvjBdt7PjXU=
---





# ARM Cortex-M 裸机烧录工具链概览

> 如何把一段 C 代码变成单片机里跑的程序？本文梳理三个物理必要组件和一个烧录流程。
>
> **前置**：需了解嵌入式裸机开发基本概念（MCU, Flash, 交叉编译）
> **工具**：本机配置位于 `H:\_Hardware\`

---

## 一、烧录的物理本质

```
源码(.c/.s) ──→ 交叉编译器 ──→ 固件(.elf) ──→ 调试服务器 ──→ 调试器硬件 ──→ 芯片Flash
```

三个**物理必需**组件（缺一个就无法烧录）：

| 组件                            | 作用                 | 本机安装                                     |
| ----------------------------- | ------------------ | ---------------------------------------- |
| **交叉编译器** (arm-none-eabi-gcc) | 把 C/汇编 编译为 ARM 机器码 | `H:\_Hardware\toolchains\arm-gcc\`       |
| **调试服务器** (OpenOCD)           | PC 与调试器之间的协议转换层    | `H:\_Hardware\toolchains\openocd\`       |
| **调试器驱动** (ST-Link / WinUSB)  | 让操作系统识别调试器硬件       | `H:\_Hardware\toolchains\stlink-driver\` |

> 三组件加起来约 300MB，而 STM32CubeIDE 完整安装约 3GB——白痴指数 15x。

---

## 二、arm-none-eabi-gcc — ARM 交叉编译器

### 2.1 名称解读

```
arm-none-eabi-gcc
 │    │    │   └── GNU C 编译器
 │    │    └── 目标 ABI：Embedded Application Binary Interface（裸机，无 OS）
 │    └── 目标系统：无操作系统（none）
 └── 目标架构：ARM
```

### 2.2 版本选择

| 项目 | 选择 | 原因 |
|------|------|------|
| 来源 | [ARM 官方 GNU Toolchain](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads) | 最权威，含 ARM 定制补丁 |
| 版本 | 15.2.rel1（2026年1月） | 当前最新稳定版 |
| 主机 | mingw-w64 x86_64（Windows 64位） | 本机 Win11 x64 |
| 格式 | .zip（非 .msi 安装器） | 便携解压即用，无需管理员权限 |

### 2.3 关键编译参数

```shell
arm-none-eabi-gcc -mcpu=cortex-m3 -mthumb -O0 -g3 -Wall \
    -T stm32f103xb.ld \           # 链接脚本（Flash/RAM 布局）
    -Wl,--gc-sections \            # 删除未引用的代码段
    -specs=nosys.specs \           # 无系统调用（裸机）
    -nostartfiles \                # 不使用标准启动文件（用自己的 startup.s）
    startup.s main.c -o firmware.elf
```

### 2.4 编译产物

| 文件 | 说明 |
|------|------|
| `.elf` | 含调试信息的完整可执行文件 |
| `.bin` | 纯二进制镜像（`arm-none-eabi-objcopy -O binary` 生成） |
| `.hex` | Intel HEX 格式（`arm-none-eabi-objcopy -O ihex` 生成） |

---

## 三、OpenOCD — 调试服务器

### 3.1 它是什么

OpenOCD（Open On-Chip Debugger）是一个**开源调试服务器**，运行在 PC 上，通过 USB 连接调试器硬件，提供 GDB 调试接口和烧录功能。

```
GDB 调试器 ──TCP:3333──→ OpenOCD ──USB──→ ST-Link ──SWD──→ STM32
烧录命令 ──Telnet:4444──→
```

### 3.2 版本选择

| 项目 | 选择 |
|------|------|
| 来源 | [xPack OpenOCD](https://github.com/xpack-dev-tools/openocd-xpack/releases) |
| 版本 | 0.12.0-7（2025年10月） |
| 原因 | xPack 提供 Windows 预编译包，免手动编译 |

### 3.3 配置文件

OpenOCD 通过 `.cfg` 文件描述硬件拓扑：

```shell
openocd -s scripts/ \
    -f interface/stlink.cfg \    # 调试器接口（ST-Link / J-Link / DAP-Link）
    -f target/stm32f1x.cfg \     # 目标芯片（STM32F1 系列）
    -c "program firmware.elf verify reset exit"
```

| 配置文件 | 作用 |
|----------|------|
| `interface/*.cfg` | 描述调试器硬件（ST-Link, J-Link, CMSIS-DAP） |
| `target/*.cfg` | 描述目标芯片的 Flash/RAM 布局和烧录算法 |
| `board/*.cfg` | 组合 interface + target，针对特定开发板 |

---

## 四、ST-Link 与 USB 驱动

### 4.1 两种驱动方案

| 方案 | 驱动 | OpenOCD 接口 | 获取难度 |
|------|------|-------------|----------|
| **ST 官方驱动** | STSW-LINK009 | `hla/stlink`（ST 专有协议） | 需 ST 官网登录下载，国内 CDN 慢 |
| **WinUSB（Zadig）** | 通用 WinUSB | `stlink`（原生 USB） | 开源工具 Zadig，GitHub 直下 5MB |

### 4.2 Zadig 使用步骤

1. 插上 ST-Link 到 USB
2. 运行 `zadig-2.9.exe`
3. Options → List All Devices
4. 下拉选择 "ST-Link Debug"（或 "STM32 STLink"）
5. 驱动选择 "WinUSB"，点击 "Replace Driver"

> **注意**：替换驱动后，Keil/STM32CubeIDE 可能无法识别 ST-Link。如需恢复，重新安装 STSW-LINK009。

---

## 五、完整烧录流程

```mermaid
graph LR
    A[main.c + startup.s] -->|arm-none-eabi-gcc| B[firmware.elf]
    B -->|openocd -f stlink.cfg -f stm32f1x.cfg| C[ST-Link]
    C -->|SWD 协议| D[STM32 Flash]
```

实际命令对应（本机）：

```shell
# 1. 编译
cd H:\_Hardware\projects\stm32f103-template
build.bat

# 2. 烧录
flash.bat
```

---

## 六、本机配置速查

```
H:\_Hardware\
├── toolchains\
│   ├── arm-gcc\          → arm-none-eabi-gcc 15.2.1 (282MB)
│   ├── openocd\          → OpenOCD 0.12.0-7 (3MB)
│   └── stlink-driver\    → Zadig 2.9 (5MB)
└── projects\
    └── stm32f103-template\
        ├── src\main.c                   （PC13 闪灯）
        ├── src\startup_stm32f103xb.s    （向量表 + Reset_Handler）
        ├── ld\stm32f103xb.ld            （64KB Flash / 20KB SRAM）
        ├── build.bat                    （三步编译脚本）
        ├── flash.bat                    （OpenOCD 烧录脚本）
        └── build\firmware.elf           （编译产物 400B）
```

**PATH 已配置**：`arm-none-eabi-gcc` 和 `openocd` 已加入用户 PATH（需新开终端生效）。

---

## 七、常见问题

| 问题 | 可能原因 | 解决 |
|------|---------|------|
| `arm-none-eabi-gcc` 命令找不到 | 当前终端未刷新 PATH | 用完整路径或新开终端 |
| `openocd` 找不到配置文件 | scripts 路径未指定 | 加 `-s scripts/` 参数 |
| OpenOCD 报 `libusb_open() failed` | ST-Link 驱动未安装 | 运行 Zadig 装 WinUSB |
| 编译报 `undefined reference` | 缺少启动文件或链接脚本 | 检查 build.bat 中所有 .s .c 文件是否包含 |
| 烧录后芯片不运行 | 未发 reset 命令 | flash.bat 末尾已有 `reset exit` |

---

## 相关链接

- 深入：`[[STM32F103 启动流程详解]]`（待创建）
- 深入：`[[OpenOCD 配置详解 - J-Link与DAP-Link]]`（待创建）
- 工具：`[[Zadig USB驱动替换指南]]`（待创建）
- 平行：`[[RISC-V 工具链安装]]`（待创建，P1）
- 平行：`[[ESP32 烧录工具链]]`（待创建，P1）
- MOC：`[[嵌入式开发工作流 MOC]]`（待创建）
- 项目：`[[对话记忆-Hardware烧录框架-2026-06-23]]`（任务跟踪与决策记录）

*（内容由AI辅助生成，人工审核）*
*（内容由AI生成，仅供参考）*
*（内容由AI生成，仅供参考）*
