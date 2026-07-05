---
title: Git忽略文件配置（.gitignore）
tags: [Git, gitignore, 隐私, 安全]
date: 2026-05-28
---

# .gitignore 忽略文件配置

> 保护私人内容不上传到 GitHub，同时保留在本地正常使用。本文提供从基础到高级的 .gitignore 配置方案。

---

## 一、.gitignore 工作原理

```
.gitignore 是一份名单，告诉 Git "这些文件/文件夹不要管"

文件 → 在 .gitignore 列表中？ → 是 → Git 忽略，不会出现在 git status 里
                              → 否 → Git 正常追踪
```

### 关键规则

| 规则 | 含义 |
|------|------|
| `文件.md` | 忽略仓库中所有名为"文件.md"的文件 |
| `/文件.md` | 忽略仓库根目录下的"文件.md" |
| `文件夹/` | 忽略整个"文件夹"目录 |
| `*.md` | 忽略所有 .md 文件 |
| `!重要.md` | 不忽略"重要.md"（覆盖前面的规则） |
| `**/test/` | 忽略任何路径下的 test 文件夹 |

> 官方文档：https://git-scm.com/docs/gitignore

---

## 二、推荐配置方案

### 2.1 完整 .gitignore 文件

在仓库根目录创建 `.gitignore`：

```gitignore
# ===== 私人内容 =====
private/
secret/
个人日记/
家庭信息/
密码相关/

# ===== 按文件名忽略 =====
*私人*.md
*密码*.md
*财务*.md
*账号*.md
*工资*.md
*身份*.md
*银行*.md
*病历*.md

# ===== 私人笔记 =====
# 取消注释以下行，添加你的具体文件
# 日记2026.md
# 个人规划-隐藏版.md
# 账号密码备份.md

# ===== 系统文件 =====
.DS_Store
Thumbs.db
*.tmp
*.bak
*.log
desktop.ini

# ===== Obsidian 缓存 =====
.obsidian/cache/
.obsidian/workspace.json
.trash/

# ===== IDE 文件（如果有） =====
.vscode/
.idea/
*.swp
*.swo
*~

# ===== 附件（可选） =====
# 如果附件很大，可以选择不提交
# attachments/large-files/
# *.mov
# *.mp4
```

### 2.2 轻量版（只保护核心隐私）

```gitignore
# 私人内容目录
private/

# 私人文件
*私人*.md
*密码*.md

# 系统文件
.DS_Store
Thumbs.db

# Obsidian 缓存
.obsidian/workspace.json
```

### 2.3 严格版（只公开学习笔记）

```gitignore
# 不公开的内容
私人*/
privat*/
!学习笔记/
!技术笔记/
!读书笔记/

# 系统
.DS_Store
Thumbs.db
```

---

## 三、操作指南

### 3.1 创建 .gitignore

```bash
# 在笔记目录创建
echo "# 私人内容" > .gitignore
echo "private/" >> .gitignore
echo "*私人*.md" >> .gitignore
```

### 3.2 移动已有私人文件

```bash
# 创建私人文件夹
mkdir private

# 移动私人文件（Git 会追踪移动）
git mv 私人日记.md private/
git mv 账号信息.md private/

# 提交改动
git commit -m "整理：将私人文件移至 private 文件夹"
git push
```

### 3.3 检查是否生效

```bash
# 创建测试文件
touch 私人日记.md

# 查看是否被忽略
git status
# 如果看不到"私人日记.md"，说明生效

# 或用命令检查
git check-ignore -v 私人日记.md
# 输出：.gitignore:2:*私人*.md 私人日记.md
```

### 3.4 对已追踪文件取消追踪

```bash
# 情况：文件已在仓库历史中，想从远程删除但保留本地

# 1. 从 Git 停止追踪但保留本地文件
git rm --cached 私人日记.md

# 2. 添加到 .gitignore
echo "私人日记.md" >> .gitignore

# 3. 提交
git commit -m "保护隐私：移除私人日记"
git push
```

---

## 四、按内容分类策略

### 4.1 按类型分类

| 分类 | 文件名模式 | 示例 |
|------|-----------|------|
| 日记 | `*日记*.md` | 2026日记.md、工作日记.md |
| 财务 | `*财务*.md`、`*工资*.md` | 个人财务.md、工资记录.md |
| 账号 | `*密码*.md`、`*账号*.md` | 账号信息.md、密码备份.md |
| 医疗 | `*病历*.md`、`*健康*.md` | 体检报告.md、病历记录.md |
| 文件 | `*身份*.md`、`*户口*.md` | 身份信息.md、户口信息.md |

### 4.2 按文件夹分类（推荐）

```
笔记目录
├── 01-学习笔记/        ← 公开
├── 02-技术笔记/        ← 公开
├── 03-读书笔记/        ← 公开
├── 04-职业规划/        ← 公开
├── private/            ← 不上传（整个文件夹忽略）
│   ├── 个人日记.md
│   ├── 账号信息.md
│   └── 财务记录.md
└── .gitignore
```

`.gitignore` 只需一行：

```gitignore
private/
```

### 4.3 混合策略（最灵活）

```gitignore
# 整体忽略 private 文件夹
private/

# 额外忽略特定模式
*密码*.md
*财务*.md
```

---

## 五、安全最佳实践

### 5.1 检查是否有隐私泄露

```bash
# 查看仓库历史中的文件列表
git log --all --full-history -- "**/private/**"

# 搜索敏感词
git log --all -p | grep -i "密码\|password\|账号"
```

### 5.2 如果误推了隐私内容

```bash
# 方案一：直接删除文件（推荐，简单）
git rm --cached 隐私文件.md
git commit -m "移除隐私文件"
git push

# 方案二：使用 git filter-branch（从整个历史删除，复杂但彻底）
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch 隐私文件.md" \
  --prune-empty -- --all
git push --force
```

### 5.3 创建前提交检查

```bash
# 在 .git/hooks/pre-commit 创建钩子：

#!/bin/bash
if git diff --cached --name-only | grep -E "密码|账号|身份证"; then
    echo "警告：检测到可能包含隐私的文件！"
    exit 1
fi
```

---

## 六、多端同步注意事项

### 6.1 .gitignore 本身需要同步

```bash
# .gitignore 是共享配置，需要提交
git add .gitignore
git commit -m "配置：添加 .gitignore 保护隐私"
git push
```

### 6.2 不同设备的私人文件

```bash
# 如果有设备特有的私人文件（如 macOS 的 Apple Notes 导出的内容）
# 可以在本地使用 .git/info/exclude（不会同步到远程）

# 编辑 .git/info/exclude
echo "本地私人文件.md" >> .git/info/exclude
```

### 6.3 保持 .gitignore 与 .git/info/exclude 的区别

| 文件 | 用途 | 同步 |
|------|------|:----:|
| `.gitignore` | 团队共享的忽略规则 | ✅ |
| `.git/info/exclude` | 个人本地忽略规则 | ❌ |

---

## 七、快速设置模板

### 7.1 针对你的场景（笔记仓库）

```gitignore
# 私人内容
私人*.md
*密码*.md
*财务*.md
*账号*.md
private/

# 系统文件
.DS_Store
Thumbs.db
*.tmp

# Obsidian
.obsidian/workspace.json
.obsidian/cache/
.trash/
```

### 7.2 一键设置

```bash
cd ~/Documents/note  # 或 H:\Note\note.git

cat > .gitignore << 'EOF'
# 私人内容
私人*.md
*密码*.md
*财务*.md
private/

# 系统文件
.DS_Store
Thumbs.db

# Obsidian
.obsidian/workspace.json
.trash/
EOF

git add .gitignore
git commit -m "配置.gitignore保护隐私"
git push
```

---

## 相关链接

- Git 学习 → [[32-Git快速入门]]
- Obsidian 同步 → [[33-Obsidian使用GitHub多端同步]]
- 索引 → [[31-双向链接索引]]
- Git 官方 .gitignore 文档：https://git-scm.com/docs/gitignore
- GitHub .gitignore 模板：https://github.com/github/gitignore