---
title: Obsidian使用GitHub多端同步
tags: [Obsidian, 同步, GitHub, Git, 多端]
date: 2026-05-28
---

# Obsidian使用GitHub多端同步

> 针对你的需求：Mac 移动使用 + 台式机在家 + 多端同步 + 私人内容不上传。本文提供完整解决方案。

---

## 一、整体方案设计

### 1.1 核心需求匹配

| 你的需求 | 解决方案 |
|----------|----------|
| **多端同步** | Git + GitHub（免费、可靠、版本控制） |
| **私人内容不上传** | `.gitignore` 文件过滤 |
| **学习 Git** | [[32-Git快速入门]] 结构化大纲 |
| **Mac + Windows** | Git 跨平台，配置一致 |

### 1.2 工作流程

```
Mac（移动） → 写笔记 → git add/commit/push → GitHub（云端）
                                    ↓
Windows（台式） → git pull → 继续写 → git add/commit/push
```

### 1.3 文件组织

```
H:\Note\note.git\          （Windows）
~/Documents/Note/          （Mac）
├── .git/                  # Git 仓库（隐藏）
├── .gitignore             # 忽略文件配置
├── *.md                   # 所有笔记文件
└── attachments/           # 附件文件夹（可选）
```

---

## 二、环境配置

### 2.1 Windows 配置

```bash
# 1. 安装 Git（如果还没装）
# 下载：https://git-scm.com/download/win

# 2. 打开 PowerShell 或 Git Bash
cd H:\Note\note.git

# 3. 初始化仓库
git init

# 4. 配置用户名和邮箱
git config --global user.name "你的名字"
git config --global user.email "你的GitHub邮箱"

# 5. 生成 SSH Key（如果还没做）
ssh-keygen -t ed25519 -C "你的GitHub邮箱"
# 一路回车
```

### 2.2 Mac 配置

```bash
# 1. 安装 Git
xcode-select --install
# 或
brew install git

# 2. 配置用户名和邮箱（与 Windows 相同）
git config --global user.name "你的名字"
git config --global user.email "你的GitHub邮箱"

# 3. 生成 SSH Key（如果 Windows 已生成，复制过来）
# 方法一：从 Windows 复制 ~/.ssh/id_ed25519 和 ~/.ssh/id_ed25519.pub 到 Mac 的 ~/.ssh/
# 方法二：在 Mac 重新生成（需要添加到 GitHub）
ssh-keygen -t ed25519 -C "你的GitHub邮箱"
```

### 2.3 GitHub 配置

1. **创建仓库**：登录 GitHub → New repository → 仓库名 `note` → **不要勾选 README**
2. **添加 SSH Key**：Settings → SSH and GPG keys → New SSH Key
   - Windows：`cat ~/.ssh/id_ed25519.pub` 复制
   - Mac：`pbcopy < ~/.ssh/id_ed25519.pub`
3. **测试连接**：
   ```bash
   ssh -T git@github.com
   # 看到 "Hi 用户名! You've successfully authenticated" 表示成功
   ```

---

## 三、同步流程

### 3.1 首次同步（Windows → GitHub）

```bash
# 在 Windows 的笔记目录
cd H:\Note\note.git

# 关联远程仓库（替换为你的仓库地址）
git remote add origin git@github.com:你的用户名/note.git

# 添加所有文件
git add .

# 首次提交
git commit -m "首次提交：初始化笔记仓库"

# 推送到 GitHub
git push -u origin main
```

### 3.2 Mac 首次获取

```bash
# 克隆仓库到 Mac
cd ~/Documents
git clone git@github.com:你的用户名/note.git

# 进入目录
cd note
```

### 3.3 日常同步流程

#### 场景 1：在 Mac 写完笔记，要同步到 Windows

```bash
# 在 Mac 的笔记目录
cd ~/Documents/note

# 1. 查看改动
git status

# 2. 添加改动
git add .

# 3. 提交
git commit -m "Mac更新：补充Git学习笔记"

# 4. 推送到 GitHub
git push
```

```bash
# 在 Windows 的笔记目录
cd H:\Note\note.git

# 拉取 Mac 的更新
git pull
```

#### 场景 2：在 Windows 写完笔记，要同步到 Mac

```bash
# 在 Windows 的笔记目录
cd H:\Note\note.git

# 提交并推送
git add .
git commit -m "Windows更新：整理考研笔记"
git push
```

```bash
# 在 Mac 的笔记目录
cd ~/Documents/note

# 拉取 Windows 的更新
git pull
```

### 3.4 冲突处理（很少发生）

如果两人同时修改了同一文件：

```bash
# 拉取时提示冲突
git pull

# 查看冲突文件（会有 <<<<<<< 标记）
# 手动编辑文件，保留需要的内容，删除冲突标记

# 解决后
git add 冲突文件.md
git commit -m "解决冲突：合并Mac和Windows的修改"
git push
```

---

## 四、私人内容保护

### 4.1 创建 `.gitignore` 文件

在笔记目录创建 `.gitignore` 文件：

```gitignore
# 私人笔记（不上传）
私人日记.md
个人财务.md
家庭信息.md
密码记录.md

# 按文件夹忽略
private/
secret/

# 按模式忽略
*私人*.md
*密码*.md
*财务*.md

# 系统文件
.DS_Store          # Mac 系统文件
Thumbs.db          # Windows 缩略图
*.tmp
*.log

# Obsidian 缓存
.obsidian/cache/
.trash/
```

### 4.2 检查忽略效果

```bash
# 查看哪些文件会被忽略
git status --ignored

# 检查 .gitignore 是否生效
git check-ignore -v 私人日记.md
```

### 4.3 如果误提交了私人文件

```bash
# 1. 从仓库删除但保留本地文件
git rm --cached 私人日记.md

# 2. 提交删除
git commit -m "移除私人文件"

# 3. 添加到 .gitignore
echo "私人日记.md" >> .gitignore

# 4. 推送
git push
```

---

## 五、Obsidian 配置

### 5.1 设置笔记目录

| 设备 | Obsidian 设置 |
|------|--------------|
| **Windows** | 打开仓库 → H:\Note\note.git |
| **Mac** | 打开仓库 → ~/Documents/note |

### 5.2 推荐插件

1. **Git**（官方插件）
   - 设置 → 核心插件 → 启用 Git
   - 自动 commit、push、pull

2. **Obsidian Git**（社区插件）
   - 更强大的 Git 集成
   - 定时自动备份

### 5.3 自动同步设置（可选）

```bash
# 创建自动同步脚本（Mac/Linux）
# ~/Documents/note/sync.sh
#!/bin/bash
cd ~/Documents/note
git add .
git commit -m "自动同步: $(date)"
git push
```

```bash
# 设置定时任务（Mac）
# 编辑 crontab
crontab -e
# 添加（每30分钟同步一次）
*/30 * * * * ~/Documents/note/sync.sh
```

---

## 六、常见问题

### 6.1 忘记 push/pull

```bash
# 先 pull 再 push（避免冲突）
git pull --rebase
git push
```

### 6.2 想回到之前版本

```bash
# 查看历史
git log --oneline

# 回到某个版本
git checkout 提交ID 文件名.md

# 或整个仓库回到某个版本
git checkout 提交ID
```

### 6.3 多设备时间线混乱

建议工作流：

```
1. 开始工作前：git pull
2. 工作期间：正常写笔记
3. 结束工作时：git add . → git commit → git push
4. 换设备：重复步骤1
```

### 6.4 SSH Key 问题

```bash
# 测试连接
ssh -T git@github.com

# 如果失败，检查
ls -la ~/.ssh/          # 确认密钥存在
ssh-add ~/.ssh/id_ed25519  # 添加到 ssh-agent
```

---

## 七、进阶优化

### 7.1 分支策略（可选）

```bash
# 创建日常分支
git checkout -b daily

# 在 daily 分支写笔记
# 定期合并到 main
git checkout main
git merge daily
```

### 7.2 GitHub Actions 自动备份（可选）

创建 `.github/workflows/backup.yml`：

```yaml
name: Daily Backup
on:
  schedule:
    - cron: '0 2 * * *'  # 每天凌晨2点
  push:
    branches: [ main ]
jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Backup to Git
        run: |
          git config --global user.name "GitHub Actions"
          git config --global user.email "actions@github.com"
          git add .
          git commit -m "自动备份: $(date)" || echo "无变更"
          git push
```

---

## 八、总结清单

### 8.1 首次设置清单

- [ ] Windows 安装 Git
- [ ] Mac 安装 Git
- [ ] 配置用户名和邮箱（两端相同）
- [ ] 生成 SSH Key（两端）
- [ ] GitHub 创建仓库
- [ ] 添加 SSH Key 到 GitHub
- [ ] Windows 初始化仓库并首次推送
- [ ] Mac 克隆仓库
- [ ] 创建 `.gitignore` 保护私人内容
- [ ] 配置 Obsidian 打开仓库

### 8.2 日常使用清单

- [ ] 开始工作前：`git pull`
- [ ] 写笔记
- [ ] 结束工作时：`git add .` → `git commit -m "描述"` → `git push`
- [ ] 换设备：重复第一步

---

## 相关链接

- Git 学习 → [[32-Git快速入门]]
- 忽略文件配置 → [[34-Git忽略文件配置]]
- 效率工具 → [[11-日常重复性工作解构与效率工具]]
- 索引 → [[31-双向链接索引]]
- 官方文档：
  - Git: https://git-scm.com/book/zh/v2
  - GitHub SSH: https://docs.github.com/en/authentication/connecting-to-github-with-ssh
  - Obsidian Git: https://help.obsidian.md/Plugins/Git