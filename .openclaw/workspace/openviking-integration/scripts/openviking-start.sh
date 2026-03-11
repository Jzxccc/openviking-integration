#!/bin/bash
# OpenViking + OpenClaw 快速启动脚本

set -e

echo "🦐 OpenViking Memory Layer - 启动检查"
echo "========================================"

# 自动从 ~/.bashrc 加载 API Key
if [ -z "$DASHSCOPE_API_KEY" ] && [ -f ~/.bashrc ]; then
    source ~/.bashrc
fi

# 检查 API Key
if [ -z "$DASHSCOPE_API_KEY" ]; then
    echo "❌ 错误：DASHSCOPE_API_KEY 未设置"
    echo ""
    echo "请先设置 API Key:"
    echo "  export DASHSCOPE_API_KEY=\"your-api-key-here\""
    echo ""
    exit 1
fi

echo "✅ API Key 已设置"

# 检查 OpenViking
if ! python3 -c "import openviking" 2>/dev/null; then
    echo "❌ 错误：OpenViking 未安装"
    echo "请运行：python3 -m pip install openviking --break-system-packages"
    exit 1
fi
echo "✅ OpenViking 已安装 ($(python3 -c 'import openviking; print(openviking.__version__)'))"

# 检查配置文件
if [ ! -f ~/.openviking/ov.conf ]; then
    echo "❌ 错误：配置文件 ~/.openviking/ov.conf 不存在"
    exit 1
fi
echo "✅ 配置文件已就绪"

# 检查插件
if [ ! -d ~/.openclaw/extensions/memory-openviking ]; then
    echo "❌ 错误：OpenClaw 插件未安装"
    exit 1
fi
echo "✅ OpenClaw 插件已安装"

# 检查 OpenClaw 配置
if ! openclaw config get plugins.enabled 2>/dev/null | grep -q "true"; then
    echo "⚠️  插件系统未启用，正在启用..."
    openclaw config set plugins.enabled true
    openclaw config set plugins.slots.memory memory-openviking
fi
echo "✅ OpenClaw 插件系统已启用"

echo ""
echo "========================================"
echo "🚀 启动 OpenClaw Gateway..."
echo "========================================"
echo ""

# 启动 OpenClaw
exec openclaw gateway
