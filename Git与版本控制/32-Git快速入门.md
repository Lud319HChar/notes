---
title: Git快速入门（带结构化大纲）
tags: [Git, 版本控制, 学习, CLI]
date: 2026-05-28
---

# Git快速入门

> 本文面向Git零基础用户，按结构化大纲组织，直接给出每步的**可执行命令**和**核心原理**。无需啃长视频，读完就能上手。

---

## 大纲（学习路径）

```
1. 核心概念（5分钟理解Git到底是什么）
   1.1 版本控制的本质
   1.2 三个工作区：工作区 → 暂存区 → 仓库
   1.3 一张图理解 commit 链

2. 首次配置（10分钟搞定环境）
   2.1 安装 Git
   2.2 配置用户名和邮箱
   2.3 配置 SSH Key（推送到GitHub必需）

3. 本地操作（你最常用的6个命令）
   3.1 git init — 创建仓库
   3.2 git add  — 添加到暂存区
   3.3 git commit — 提交到仓库
   3.4 git status — 查看状态
   3.5 git log — 查看历史
   3.6 git diff — 查看改动

4. 远程操作（GitHub同步的核心）
   4.1 git clone — 下载仓库
   4.2 git push — 上传提交
   4.3 git pull — 拉取更新
   4.4 远程仓库管理（remote）

5. 分支管理（协作必备）
   5.1 git branch — 分支操作
   5.2 git checkout / switch — 切换分支
   5.3 git merge — 合并分支
   5.4 分支策略：单人项目只需 main

6. 撤销与回退（出错不用慌）
   6.1 git restore — 撤销工作区改动
   6.2 git reset — 回退 commit
   6.3 git revert — 安全回退

7. 日常使用模板（直接复制的工作流）
   7.1 单人笔记同步流程
   7.2 多人协作流程
```

---

## 1. 核心概念

### 1.1 版本控制的本质

Git 是一台"时光机"。每次 `git commit` 就给当前文件拍一张快照，你可以随时回到任意一张快照。

```
时间线：commit A → commit B → commit C → commit D（最新）
          ↑                        ↑
     可以回到这里              也可以回到这里
```

### 1.2 三个工作区

```
工作区（你的文件）  →  git add  →  暂存区（购物车）  →  git commit  →  仓库（永久存档）
   ↑                                                                    |
   └────────────────── git checkout / restore ──────────────────────────┘
```

| 区域 | 含义 | 类比 |
|------|------|------|
| **工作区** | 你正在编辑的文件 | 桌面上的草稿 |
| **暂存区** | 标记为"下次提交"的文件 | 购物车 |
| **仓库** | 永久保存的历史记录 | 档案馆 |

### 1.3 一张图理解 commit 链

```
commit a1b2c3  ←  commit d4e5f6  ←  commit g7h8i9  ←  HEAD（当前位置）
   "初始化"         "写了考研笔记"      "补充了时间线"
```

每个 commit 都指向它的前一个 commit，形成一条链。`HEAD` 指向你当前所在的 commit。

---

## 2. 首次配置

### 2.1 安装 Git

| 系统 | 安装方式 |
|------|----------|
| **Windows** | 下载安装器 https://git-scm.com/download/win |
| **macOS** | 终端运行 `xcode-select --install` 或 `brew install git` |

安装后验证：

```bash
git --version
```

### 2.2 配置用户名和邮箱

```bash
git config --global user.name "你的名字"
git config --global user.email "你的GitHub邮箱"

# 验证配置
git config --global --list
```

### 2.3 配置 SSH Key（免密推送到GitHub）

```bash
# 1. 生成密钥（一路回车）
ssh-keygen -t ed25519 -C "你的GitHub邮箱"

# 2. 复制公钥
# macOS:
cat ~/.ssh/id_ed25519.pub | pbcopy
# Windows (PowerShell):
Get-Content ~/.ssh/id_ed25519.pub | Set-Clipboard

# 3. 粘贴到 GitHub → Settings → SSH and GPG keys → New SSH Key
```

> 官方信息源：Git 官网 https://git-scm.com
> GitHub SSH 文档 https://docs.github.com/en/authentication/connecting-to-github-with-ssh

---

## 3. 本地操作（6个核心命令）

### 3.1 `git init` — 创建仓库

```bash
cd /你的笔记目录
git init          # 在当前目录创建 .git 隐藏文件夹
```

### 3.2 `git add` — 添加到暂存区

```bash
git add 文件名.md        # 添加单个文件
git add .               # 添加当前目录所有变更
git add -A              # 添加整个仓库所有变更
```

### 3.3 `git commit` — 提交到仓库

```bash
git commit -m "描述这次改了什么"

# 好的提交信息格式：
git commit -m "新增：14-考研笔记，补充2026时间线"
git commit -m "修改：12-大三出路，更新选调生报名条件"
```

### 3.4 `git status` — 查看状态

```bash
git status              # 查看有哪些文件改了、哪些还没 add
git status -s           # 简短模式
```

### 3.5 `git log` — 查看历史

```bash
git log --oneline       # 一行一个 commit（推荐）
git log --oneline -5    # 只看最近 5 个
git log --graph         # 图形化分支历史
```

### 3.6 `git diff` — 查看改动

```bash
git diff                # 工作区 vs 暂存区（还没 add 的改动）
git diff --staged       # 暂存区 vs 仓库（还没 commit 的改动）
```

---

## 4. 远程操作（GitHub同步）

### 4.1 关联远程仓库

```bash
# 先在 GitHub 创建空仓库（不要勾选 README）
# 然后关联：

git remote add origin git@github.com:你的用户名/仓库名.git

# 验证：
git remote -v
```

### 4.2 `git push` — 上传

```bash
git push -u origin main     # 首次推送（-u 设置默认上游）
git push                    # 之后直接 push 即可
```

### 4.3 `git clone` — 下载（新电脑）

```bash
git clone git@github.com:你的用户名/仓库名.git
```

### 4.4 `git pull` — 拉取更新

```bash
git pull                    # 拉取 + 自动合并
```

---

## 5. 分支管理

### 单人项目：只需 `main` 分支

```bash
git branch                  # 查看所有分支
git checkout -b dev         # 新建并切换到 dev 分支（实验性改动用）
git checkout main           # 切回 main
git merge dev               # 把 dev 合并到 main
git branch -d dev           # 删除 dev
```

### 日常原则

| 场景 | 做法 |
|------|------|
| 日常笔记更新 | 直接在 `main` 上 commit → push |
| 大改笔记结构 | 新建 `refactor` 分支，改完再合并 |
| 不确定要不要的改动 | 新建 `experiment` 分支 |

---

## 6. 撤销与回退

### 6.1 撤销工作区改动

```bash
git restore 文件名.md            # 放弃单个文件的改动
git restore .                    # 放弃所有改动（⚠️ 不可恢复）
```

### 6.2 回退 commit

```bash
git reset HEAD~1                 # 撤销最近1次commit，改动回到工作区
git reset --hard HEAD~1          # 撤销最近1次commit，改动也删除（⚠️ 危险）
```

### 6.3 安全回退（推荐）

```bash
git revert HEAD                  # 创建一个新commit来"撤销"上一次改动
# 不会删除历史，推荐用于已推送的 commit
```

---

## 7. 日常使用模板

### 7.1 单人笔记同步（你的场景）

```bash
# === 每天开始写笔记前 ===
cd ~/你的笔记目录
git pull                        # 拉取其他设备的最新改动

# === 写完笔记后 ===
git add .                       # 添加所有改动
git commit -m "2026-05-28：补充Git学习笔记"
git push                        # 推送到GitHub

# === 换到另一台电脑 ===
git pull                        # 拉取最新改动，继续写
```

### 7.2 犯错急救

| 问题 | 命令 |
|------|------|
| commit 信息写错了 | `git commit --amend -m "新信息"` |
| add 了不该 add 的文件 | `git restore --staged 文件名` |
| 想把文件恢复到上次 commit 的状态 | `git restore 文件名` |
| 忘了刚才改了啥 | `git diff` 或 `git log --oneline` |

---

## 学习资源

| 资源 | 地址 | 特点 |
|------|------|------|
| **官方文档** | https://git-scm.com/book/zh/v2 | 最权威，有中文版 |
| **GitHub Skills** | https://skills.github.com | 交互式学习，免费 |
| **Learn Git Branching** | https://learngitbranching.js.org | 可视化学习分支操作 |
| **Oh Shit, Git!?!** | https://ohshitgit.com | 常见错误速查 |

---

## 相关链接

- Obsidian 同步实操 → [[33-Obsidian使用GitHub多端同步]]
- 忽略文件配置 → [[34-Git忽略文件配置]]
- 效率工具 → [[11-日常重复性工作解构与效率工具]]
- 索引 → [[31-双向链接索引]]