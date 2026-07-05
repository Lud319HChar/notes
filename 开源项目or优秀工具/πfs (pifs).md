---
title: "πfs (pifs)"
tags:
  - 开源项目
  - 文件系统
  - 讽刺项目
  - π
created: 2026-06-18
updated: 2026-06-18
category: 开源项目
---

## 基本信息

| 属性 | 内容 |
|---|---|
| 项目名称 | πfs (pifs) |
| 原始仓库 | [philipl/pifs](https://github.com/philipl/pifs) |
| C++ Fork | [bryanchance/pifs](https://github.com/bryanchance/pifs) |
| 作者 | philipl；bryanchance 用 C++ constexprs 做了编译时加速 |
| 语言 | C（原始）/ C++（bryanchance fork） |
| 姊妹项目 | [philipl/inferencefs](https://github.com/philipl/inferencefs) |

## 技术栈

| 组件 | 说明 |
|---|---|
| FUSE | 用户空间文件系统框架 |
| BBP 公式 | Bailey–Borwein–Plouffe 公式，逐位提取 π 的十六进制位 |
| autoconf / automake | 构建系统（原始版本） |
| libfuse | FUSE 运行时依赖 |
| CMake | 构建系统（bryanchance fork） |
| C++ constexprs | 编译时 π 计算加速（bryanchance fork） |

## 核心概念

πfs 的核心思想是一个精致的技术笑话：**π 被猜想为正规数（normal number）**，即所有有限数字序列都能在其中出现。因此理论上任何文件的内容都"已经存在于 π 中"——只需记录文件每个字节在 π 中的位置（偏移量）和长度，就能"取回"文件，从而达到所谓"100% 压缩"。

实际做法是：将文件按单个字节拆分，用 BBP 公式在 π 的十六进制展开中查找每个字节的出现位置，把位置索引存入 metadata directory。读取时再根据索引从 π 中提取字节重组文件。

## 为什么它是"笑话"

### 1. π 的正规性未被证明

π 是否包含所有有限序列仍是猜想，数学前提不成立。项目本身也坦承这是"conjectured"。

### 2. 索引膨胀——元数据远大于数据

存储文件字节的 π 位置所需的元数据，远大于原文件本身。以每字节一个索引计，元数据规模数倍于原文件。"100% 压缩"相当于把数据体积转移成了元数据体积。

### 3. 查找代价天文数字

在 π 中搜索长字节序列极其缓慢。README 自嘲"存 400 行文本花了五分钟"，并开玩笑说"别担心，还有摩尔定律"。

### 4. 恢复完全依赖元数据

丢失 metadata directory 即永久丢失文件。"数据永远在 π 里"没有实际意义——没有索引就无法定位和提取。

### 5. 可运行不代表可用

技术上能通过 FUSE 挂载、读写，但完全不适用于实际存储。

## 项目价值

- 这是一份**可运行的技术讽刺原型**，用它荒诞的设计把"100% 压缩""元数据轻量""索引即存储"等叙事推到极端
- 提醒开发者评估存储方案时不能只看"数据放哪"，还要看**索引成本、重建代价、丢失后的责任归属**
- README 以夸张的产品发布语气写成，本身带有自嘲性质，同时列出了"Cloud based π lookup""πfs for Hadoop"等玩笑式未来方向

> πfs 妙在自嘲，也狠在照妖：凡称零成本存储者，多半把账藏进了元数据。

## 相关变体

### PiPress（Jaxkr/PiPress）

| 属性 | 内容 |
|---|---|
| 仓库 | [Jaxkr/PiPress](https://github.com/Jaxkr/PiPress) |
| 语言 | Python 3 |
| 依赖 | MessagePack、pi-billion.txt（1GB 的 π 前 10 亿位文本文件） |
| 性能 | 压缩 50KB 图片约需 3 分钟 |
| 压缩效果 | 最终文件通常比原文件大 3~5 倍 |

## 相关链接

- [[awesome]] — 笔记总索引
