# 🚀 推送到 GitHub 指南

## 方式一：使用 GitHub CLI（推荐）

### 安装 gh

```bash
# Ubuntu/Debian
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh -y

# 验证安装
gh --version
```

### 创建仓库并推送

```bash
cd /home/chaser/openviking-release

# 登录 GitHub
gh auth login

# 创建新仓库
gh repo create openviking-integration --public --source=. --remote=origin --push
```

## 方式二：手动推送

### 1. 在 GitHub 创建仓库

访问 https://github.com/new

- **Repository name**: `openviking-integration`
- **Description**: `OpenViking 一键集成包`
- **Public**
- **不要** 初始化 README
- 点击 "Create repository"

### 2. 推送代码

```bash
cd /home/chaser/openviking-release

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/openviking-integration.git

# 推送
git push -u origin master
```

## 验证

访问：https://github.com/YOUR_USERNAME/openviking-integration

## 分享

其他人可以：

```bash
git clone https://github.com/YOUR_USERNAME/openviking-integration.git
cd openviking-integration
./scripts/install-openviking.sh
```
