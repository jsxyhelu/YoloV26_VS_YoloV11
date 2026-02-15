# GitHub 仓库创建指南

## 概述

本指南指导你如何在 GitHub 网站上创建仓库，然后将本地代码推送到 GitHub。

## 步骤 1: 登录 GitHub

1. 访问 [github.com](https://github.com)
2. 登录你的 GitHub 账户

## 步骤 2: 创建新仓库

### 方法 A: 使用网页界面（推荐）

1. 点击右上角的 **+** 号
2. 选择 **"New repository"**
3. 填写仓库信息：
   - **Repository name**: `YoloV26_VS_YoloV11`
   - **Description**: `YOLOv26 - YOLOv11 to YOLOv26 migration project with OBB training notebooks and documentation`
   - **Visibility**: 选择 **Public**（公开）或 **Private**（私有）
   - **Initialize**: 选择 **"Add a README file"**（可选）
4. 点击 **"Create repository"**

### 方法 B: 使用 GitHub CLI（需要安装 gh）

```bash
# 安装 GitHub CLI
# Windows: winget install --id GitHub.cli gh
# Linux/Mac: brew install gh

# 登录
gh auth login

# 创建仓库
gh repo create YoloV26_VS_YoloV11 --public --description "YOLOv26 - YOLOv11 to YOLOv26 migration project with OBB training notebooks and documentation"
```

## 步骤 3: 推送本地代码到 GitHub

### 确认本地代码已准备好

在推送之前，确认：
- ✅ Git 仓库已初始化（`git init`）
- ✅ 所有文件已添加（`git add .`）
- ✅ 初始提交已创建（`git commit -m "..."`）
- ✅ 远程地址已设置（`git remote set-url`）

### 推送命令

```bash
# 推送到 GitHub
git push -u origin main

# 如果是首次推送，可能需要设置上游分支
git push -u origin main --set-upstream

# 强制推送（如果需要）
git push -u origin main --force
```

## 步骤 4: 验证推送结果

推送完成后：
1. 访问 [github.com/jsxyhelu/YoloV26_VS_YoloV11](https://github.com/jsxyhelu/YoloV26_VS_YoloV11)
2. 验证所有文件都已上传
3. 检查 README.md 是否正确显示

## 常见问题

### 问题 1: 认证失败

**错误**: `fatal: Authentication failed`

**解决**:
```bash
# 重新登录 GitHub CLI
gh auth login

# 或者配置个人访问令牌
git config --global credential.helper store
git config --global user.name "your-username"
git config --global user.email "your-email@example.com"
```

### 问题 2: 推送被拒绝

**错误**: `! [rejected]`

**解决**:
```bash
# 拉取最新代码
git pull origin main

# 合并冲突
git merge origin/main

# 重新推送
git push -u origin main
```

### 问题 3: 远程仓库不存在

**错误**: `fatal: repository not found`

**解决**:
- 确认仓库名称正确：`YoloV26_VS_YoloV11`
- 确认仓库已创建
- 重新设置远程地址：`git remote set-url origin https://github.com/jsxyhelu/YoloV26_VS_YoloV11.git`

### 问题 4: 分支名称不匹配

**错误**: `src refspec main does not match any`

**解决**:
```bash
# 查看当前分支
git branch

# 切换到正确分支
git checkout main

# 或者重命名分支
git branch -M main

# 推送
git push -u origin main
```

## 验证清单

在推送前，请确认：

- [ ] 已在 GitHub 网站创建仓库 `YoloV26_VS_YoloV11`
- [ ] 仓库名称拼写正确
- [ ] 本地 Git 仓库已初始化
- [ ] 所有文件已添加到 Git
- [ ] 初始提交已创建
- [ ] 远程地址已正确设置

## 推送后的操作

推送成功后：

1. **验证文件**: 检查所有文件都已上传
2. **测试 Notebook**: 在 Kaggle 上运行 Notebook 确保正常工作
3. **更新文档**: 根据需要更新 README.md
4. **创建 Release**: 可以为训练好的模型创建 Release
5. **设置 Issues**: 启用 Issues 用于问题跟踪

## 快速参考

### Git 常用命令

```bash
# 查看状态
git status

# 查看提交历史
git log --oneline

# 查看远程仓库
git remote -v

# 查看分支
git branch -a

# 查看差异
git diff

# 撤销更改
git reset --hard HEAD~1
```

### GitHub CLI 命令

```bash
# 查看仓库
gh repo view

# 列出仓库
gh repo list

# 克隆仓库
gh repo clone jsxyhelu/YoloV26_VS_YoloV11

# 创建 Issue
gh issue create --title "Bug report" --body "Description"

# 查看 Issues
gh issue list
```

---

**创建日期**: 2026-02-15
**作者**: jsxyhelu(AI赋能)
**版本**: 1.0
