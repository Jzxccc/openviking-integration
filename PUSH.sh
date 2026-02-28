#!/bin/bash
# 一键推送到 GitHub

cd /home/chaser/openviking-release

echo "🚀 开始推送到 GitHub..."
echo ""

# 设置远程仓库
git remote set-url origin https://github.com/Jzxccc/openviking-integration.git

# 推送
echo "请输入 GitHub 用户名和密码（或 Personal Access Token）"
git push -u origin main

echo ""
echo "✅ 推送完成！"
echo ""
echo "访问仓库查看："
echo "https://github.com/Jzxccc/openviking-integration"
