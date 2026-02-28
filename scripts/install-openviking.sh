#!/bin/bash
# OpenViking 一键安装脚本
# 自动完成 OpenViking 记忆层的安装和配置

set -e

echo "========================================"
echo "🦐 OpenViking 一键安装脚本"
echo "========================================"
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印函数
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# 检查 Python
check_python() {
    echo "检查 Python 环境..."
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python $PYTHON_VERSION 已安装"
        return 0
    else
        print_error "Python3 未安装"
        return 1
    fi
}

# 检查 pip
check_pip() {
    echo "检查 pip..."
    if python3 -m pip --version &> /dev/null; then
        print_success "pip 已安装"
        return 0
    else
        print_warning "pip 未安装，尝试安装..."
        curl https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
        python3 /tmp/get-pip.py --user --break-system-packages
        if python3 -m pip --version &> /dev/null; then
            print_success "pip 安装成功"
            return 0
        else
            print_error "pip 安装失败"
            return 1
        fi
    fi
}

# 配置 pip 镜像源
config_pip_mirror() {
    echo "配置 pip 阿里云镜像源..."
    python3 -m pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/
    python3 -m pip config set global.trusted-host mirrors.aliyun.com
    print_success "pip 镜像源已配置"
}

# 安装 OpenViking
install_openviking() {
    echo "安装 OpenViking..."
    python3 -m pip install openviking --break-system-packages
    if python3 -c "import openviking" &> /dev/null; then
        OV_VERSION=$(python3 -c "import openviking; print(openviking.__version__)")
        print_success "OpenViking $OV_VERSION 安装成功"
        return 0
    else
        print_error "OpenViking 安装失败"
        return 1
    fi
}

# 创建配置文件
create_config() {
    echo "创建 OpenViking 配置文件..."
    
    # 提示用户输入 API Key
    echo ""
    echo "请输入你的 DashScope API Key:"
    echo "(如果没有，请访问 https://dashscope.console.aliyun.com/ 获取)"
    read -p "API Key: " DASHSCOPE_API_KEY
    
    if [ -z "$DASHSCOPE_API_KEY" ]; then
        print_error "API Key 不能为空"
        return 1
    fi
    
    # 创建配置目录
    mkdir -p ~/.openviking
    
    # 创建配置文件
    cat > ~/.openviking/ov.conf << EOF
{
  "storage": {
    "workspace": "/home/chaser/.openviking/data"
  },
  "log": {
    "level": "INFO",
    "output": "stdout"
  },
  "embedding": {
    "dense": {
      "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
      "api_key": "${DASHSCOPE_API_KEY}",
      "provider": "openai",
      "dimension": 1024,
      "model": "text-embedding-v4"
    }
  },
  "vlm": {
    "api_base": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "api_key": "${DASHSCOPE_API_KEY}",
    "provider": "litellm",
    "model": "dashscope/qwen-plus"
  },
  "auto_generate_l0": true,
  "auto_generate_l1": true,
  "enable_memory_decay": true,
  "memory_decay_check_interval": 3600
}
EOF
    
    print_success "配置文件已创建：~/.openviking/ov.conf"
    
    # 保存到 bashrc
    if ! grep -q "DASHSCOPE_API_KEY" ~/.bashrc 2>/dev/null; then
        echo "export DASHSCOPE_API_KEY=\"${DASHSCOPE_API_KEY}\"" >> ~/.bashrc
        print_success "API Key 已保存到 ~/.bashrc"
    fi
    
    # 设置环境变量
    export DASHSCOPE_API_KEY="${DASHSCOPE_API_KEY}"
}

# 安装 OpenClaw 插件
install_openclaw_plugin() {
    echo "安装 OpenClaw OpenViking 插件..."
    
    # 创建插件目录
    mkdir -p ~/.openclaw/extensions/memory-openviking
    
    # 复制插件文件（从源码或工作区）
    if [ -d "/home/chaser/.openclaw/workspace/openviking-src/examples/openclaw-memory-plugin" ]; then
        cp /home/chaser/.openclaw/workspace/openviking-src/examples/openclaw-memory-plugin/{index.ts,config.ts,openclaw.plugin.json,package.json,.gitignore} \
           ~/.openclaw/extensions/memory-openviking/
        print_success "插件文件已复制"
    else
        print_error "未找到 OpenViking 源码目录"
        return 1
    fi
    
    # 安装依赖
    cd ~/.openclaw/extensions/memory-openviking
    npm install
    print_success "插件依赖已安装"
}

# 配置 OpenClaw
config_openclaw() {
    echo "配置 OpenClaw..."
    
    # 启用插件系统
    openclaw config set plugins.enabled true
    print_success "插件系统已启用"
    
    # 设置记忆插件
    openclaw config set plugins.slots.memory memory-openviking
    print_success "记忆插件已设置为 memory-openviking"
    
    # 配置插件参数
    openclaw config set plugins.entries.memory-openviking.config.mode "local"
    openclaw config set plugins.entries.memory-openviking.config.configPath "~/.openviking/ov.conf"
    openclaw config set plugins.entries.memory-openviking.config.targetUri "viking://"
    openclaw config set plugins.entries.memory-openviking.config.autoRecall true --json
    openclaw config set plugins.entries.memory-openviking.config.autoCapture true --json
    print_success "插件参数已配置"
}

# 测试安装
test_installation() {
    echo "测试 OpenViking 安装..."
    
    python3 << 'EOF'
import openviking as ov

try:
    client = ov.SyncOpenViking(path='/home/chaser/.openviking/data')
    client.initialize()
    print("✅ OpenViking 初始化成功")
    client.close()
except Exception as e:
    print(f"❌ OpenViking 测试失败：{e}")
    exit(1)
EOF
}

# 显示使用说明
show_usage() {
    echo ""
    echo "========================================"
    echo "🎉 OpenViking 安装完成！"
    echo "========================================"
    echo ""
    echo "📊 安装信息:"
    echo "  - OpenViking 已安装到系统"
    echo "  - 配置文件：~/.openviking/ov.conf"
    echo "  - OpenClaw 插件：~/.openclaw/extensions/memory-openviking"
    echo ""
    echo "🚀 下一步:"
    echo "  1. 重启 OpenClaw Gateway:"
    echo "     openclaw gateway restart"
    echo ""
    echo "  2. 访问 Dashboard 查看 Usage 统计:"
    echo "     http://127.0.0.1:18789/?tab=usage"
    echo ""
    echo "  3. 查看 Token 统计面板:"
    echo "     启动统计服务器：~/workspace/scripts/start-openclaw-stats.sh"
    echo "     访问：http://127.0.0.1:8081/"
    echo ""
    echo "📚 相关文档:"
    echo "  - ~/workspace/scripts/README_DASHBOARD_INJECTION.md"
    echo "  - ~/workspace/scripts/OPENVIKING_INTEGRATION.md"
    echo ""
    echo "========================================"
}

# 主函数
main() {
    echo ""
    
    # 检查环境
    check_python || exit 1
    check_pip || exit 1
    
    echo ""
    
    # 配置和安装
    config_pip_mirror
    install_openviking || exit 1
    
    echo ""
    create_config || exit 1
    
    echo ""
    install_openclaw_plugin || exit 1
    
    echo ""
    config_openclaw
    
    echo ""
    test_installation
    
    echo ""
    show_usage
}

# 运行主函数
main
