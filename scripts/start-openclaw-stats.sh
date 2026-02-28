#!/bin/bash
# OpenClaw Token 统计面板启动脚本

set -e

echo "🦐 OpenClaw Token 统计服务器"
echo "================================"

# 检查是否已有进程运行
if pgrep -f "openclaw_stats_api.py" > /dev/null 2>&1; then
    echo "⚠️  服务器已在运行"
    echo "📊 访问地址：http://127.0.0.1:8081/"
    echo ""
    echo "停止服务器：pkill -f openclaw_stats_api.py"
    exit 0
fi

# 启动服务器
cd /home/chaser/.openclaw/workspace/scripts
nohup python3 openclaw_stats_api.py 8081 > /tmp/openclaw_stats.log 2>&1 &

# 等待启动
sleep 2

# 检查是否成功启动
if pgrep -f "openclaw_stats_api.py" > /dev/null 2>&1; then
    echo "✅ 服务器已启动"
    echo ""
    echo "📊 访问地址：http://127.0.0.1:8081/"
    echo "📁 数据路径：~/.openclaw/agents/main/sessions/"
    echo ""
    echo "API 端点:"
    echo "  GET /api/stats     - 完整统计"
    echo "  GET /api/savings   - Token 节省"
    echo "  GET /api/sessions  - 会话列表"
    echo ""
    echo "停止服务器：pkill -f openclaw_stats_api.py"
    echo "查看日志：tail -f /tmp/openclaw_stats.log"
else
    echo "❌ 启动失败，请查看日志："
    cat /tmp/openclaw_stats.log
    exit 1
fi
