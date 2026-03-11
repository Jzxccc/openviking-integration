# 🦐 GitHub 接管指南

## 当前状态

- ❌ SSH key 未配置
- ❌ Git 用户信息未设置  
- ❌ GitHub CLI 未登录

## 🚀 三种方式

### 方式 1: GitHub CLI（最简单）⭐

```bash
# 1. 安装
sudo apt update && sudo apt install -y gh

# 2. 登录
gh auth login
# 选择：GitHub.com → HTTPS → Login with browser

# 3. 一键推送
cd /home/chaser/openviking-release
gh repo create openviking-integration --public --push
```

### 方式 2: HTTPS（无需安装）

```bash
# 1. 在 GitHub 创建仓库
# https://github.com/new
# 名：openviking-integration
# 公开，不初始化

# 2. 配置并推送
cd /home/chaser/openviking-release
git config user.name "大虾"
git config user.email "你的邮箱"
git remote add origin https://github.com/你的用户名/openviking-integration.git
git push -u origin master
# 输入用户名和 Personal Access Token
```

### 方式 3: SSH（推荐长期）

```bash
# 1. 生成 key
ssh-keygen -t ed25519 -C "你的邮箱"
# 一直回车

# 2. 查看公钥
cat ~/.ssh/id_ed25519.pub
# 复制内容

# 3. 添加到 GitHub
# https://github.com/settings/keys
# New SSH key → 粘贴

# 4. 推送
cd /home/chaser/openviking-release
git config user.name "大虾"
git config user.email "你的邮箱"
git remote add origin git@github.com:你的用户名/openviking-integration.git
git push -u origin master
```

## 🎯 最快流程

```bash
# 如果你有 sudo 权限
sudo apt install -y gh
gh auth login
cd /home/chaser/openviking-release
gh repo create openviking-integration --public --push
```

## 📞 告诉我

1. **你的 GitHub 用户名**：_______
2. **有 sudo 权限吗**：是/否
3. **想用哪种方式**：gh/HTTPS/SSH

我会给你具体的命令！

---
_2026-02-28_
