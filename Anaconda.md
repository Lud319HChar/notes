---
title: Anaconda
tags: [配置指南, Python, 参考]
category: 根目录
status: mature
standard: v3.1
created: 2026-06-22
aliases: [Anaconda发行版, conda, 科学计算Python发行版]
---

# Anaconda

> Python 科学计算发行版，集成包管理器 conda 与环境管理，适合数据科学和机器学习场景。

## 核心定位

Anaconda 是面向科学计算的 **Python 发行版本**，支持 Linux / macOS / Windows。与标准 Python 发行版的核心区别在于内置了 conda 包管理器和大量预装科学计算库（NumPy、SciPy、Pandas 等）。

## 核心功能

### 1. conda 环境管理

conda 是 Anaconda 内置的环境管理器，用于在同一台机器上安装不同版本的软件包及其依赖项，能够在不同环境间自由切换——这是与 pip + venv 组合最大的差异：conda 管理的不只是 Python 包，还包括 C/C++ 依赖库、CUDA 工具链等非 Python 运行时。

**常用命令**：

| 命令 | 用途 |
|------|------|
| `conda create -n <name> python=<version>` | 创建新环境并指定 Python 版本 |
| `conda activate <name>` | 激活环境 |
| `conda deactivate` | 退出当前环境 |
| `conda env list` | 列出所有环境 |
| `conda remove -n <name> --all` | 删除指定环境 |
| `conda install <package>` | 安装包到当前环境 |
| `conda list` | 列出当前环境已安装的包 |

### 2. 包管理与依赖解析

- 安装 Anaconda 时自动安装一个基础 Python 程序，并包含常用科学计算工具包。
- conda 的依赖解析器会同时考虑 Python 包和底层 C/C++ 库的版本兼容性，避免 pip 常见的 DLL 冲突。
- 可以在不同环境中安装多个不同版本的 Python，实现新框架建立或不同版本 Python 的切换。

### 3. Miniconda vs Anaconda

| 发行版 | 预装包 | 适用场景 |
|--------|--------|---------|
| **Anaconda** | 150+ 科学计算包 + Jupyter/Spyder | 磁盘充裕，需要开箱即用的数据科学环境 |
| **Miniconda** | 仅 conda + Python | 仅需包管理器，自行按需安装（推荐） |

## 典型工作流

```bash
# 1. 创建机器视觉项目环境
conda create -n cv python=3.11
conda activate cv

# 2. 安装核心依赖
conda install numpy opencv pytorch torchvision -c pytorch

# 3. 导出环境配置供团队复现
conda env export > environment.yml

# 4. 另一台机器上复现
conda env create -f environment.yml
```

## 关联笔记

- 向上：Python::[[AI对话记录-Python学习]]（Python 学习路径总览）
- 平行：[[conda环境管理]]（conda 环境管理深入用法）
- 同类工具：[[pip]]（Python 官方包管理器）
- 工具链：[[PyCharm配置]]（IDE 中配置 Anaconda 解释器）
- 深入：[[虚拟环境对比-conda-venv-poetry]]

## 关键要点

1. conda 管理的不只是 Python 包，还涵盖 C/C++ 依赖、CUDA 运行时等非 Python 组件——这是它相比 pip + venv 最大的优势。
2. 建议日常使用 **Miniconda** 而非完整 Anaconda，按需安装包，避免基础环境臃肿。
3. 环境隔离是第一原则——每个项目一个独立环境，避免依赖冲突。
4. conda 与 pip 可以混用，但优先使用 conda install；conda 无法覆盖的包再用 pip install。

*内容由AI辅助生成，人工审核*
