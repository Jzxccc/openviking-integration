# 🦐 OpenViking 一键安装脚本

自动完成 OpenViking 记忆层的安装和配置，无需手动操作。

## 🚀 快速开始

```bash
# 执行安装脚本
/home/chaser/.openclaw/workspace/scripts/install-openviking.sh
```

## 📋 脚本功能

### 1. 环境检查
- ✅ 检查 Python 版本 (>= 3.10)
- ✅ 检查 pip 是否安装
- ✅ 自动安装 pip（如果需要）

### 2. 配置优化
- ✅ 配置 pip 阿里云镜像源（加速下载）
- ✅ 检查 Node.js 和 npm

### 3. 安装 OpenViking
- ✅ 从 PyPI 安装 OpenViking
- ✅ 验证安装是否成功

### 4. 创建配置
- ✅ 提示输入 DashScope API Key
- ✅ 创建配置文件 `~/.openviking/ov.conf`
- ✅ 保存 API Key 到 `~/.bashrc`

### 5. 安装 OpenClaw 插件
- ✅ 复制插件文件到 `~/.openclaw/extensions/`
- ✅ 安装 npm 依赖

### 6. 配置 OpenClaw
- ✅ 启用插件系统
- ✅ 设置记忆插件为 `memory-openviking`
- ✅ 配置自动捕获和自动回忆

### 7. 测试验证
- ✅ 测试 OpenViking 初始化
- ✅ 显示安装完成信息

## 📝 使用示例

### 标准安装

```bash
./install-openviking.sh
```

脚本会提示你输入 API Key：

```
请输入你的 DashScope API Key:
(如果没有，请访问 https://dashscope.console.aliyun.com/ 获取)
API Key: sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

### 非交互模式（提供 API Key）

```bash
export DASHSCOPE_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxx"
./install-openviking.sh
```

## 🎯 安装完成后

### 1. 重启 OpenClaw Gateway

```bash
openclaw gateway restart
```

### 2. 验证安装

访问 Dashboard 的 Usage 页面：
```
http://127.0.0.1:18789/?tab=usage
```

应该能看到粉红色的 OpenViking Token 节省卡片。

### 3. 查看统计面板

启动 Token 统计服务器：
```bash
/home/chaser/.openclaw/workspace/scripts/start-openclaw-stats.sh
```

访问统计面板：
```
http://127.0.0.1:8081/
```

## 📦 安装的文件

```
~/.openviking/
└── ov.conf              # OpenViking 配置文件

~/.openclaw/extensions/
└── memory-openviking/   # OpenClaw 插件
    ├── index.ts
    ├── config.ts
    ├── package.json
    └── ...

~/.openclaw/workspace/scripts/
├── install-openviking.sh     # 安装脚本
├── openclaw_stats_api.py     # 统计 API
├── openclaw_stats.html       # 统计页面
└── start-openclaw-stats.sh   # 启动脚本
```

## 🔧 故障排查

### Python 版本过低

```bash
# 检查版本
python3 --version

# 如果 < 3.10，需要升级
# Ubuntu/Debian:
sudo apt install python3.11 python3.11-venv python3.11-dev

# 或者使用 pyenv
curl https://pyenv.run | bash
pyenv install 3.11.0
pyenv global 3.11.0
```

### pip 安装失败

```bash
# 手动安装 pip
curl https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
python3 /tmp/get-pip.py --user --break-system-packages
```

### npm install 失败

```bash
# 检查 Node.js 版本
node -v

# 如果 < 22，需要升级
curl -fsSL https://rpm.nodesource.com/setup_22.x | sudo bash -
sudo dnf install -y nodejs
```

### OpenClaw 命令不存在

```bash
# 检查 OpenClaw 安装
openclaw --version

# 如果未安装
npm install -g openclaw
```

## 📚 相关文档

- [Dashboard 注入指南](./README_DASHBOARD_INJECTION.md)
- [OpenViking 集成文档](./OPENVIKING_INTEGRATION.md)
- [Token 统计面板](./README_OPENCLAW_STATS.md)
- [源码修改说明](./SOURCE_MODIFICATION_COMPLETE.md)

## 🎨 效果预览

安装完成后，Usage 页面会显示：

```
┌─────────────────────────────────────────────────────┐
│  🎯 OpenViking Token 节省                             │
│  通过 OpenViking 记忆层，已优化 264 次 API 调用            │
│                                    17.5%            │
│                                    节省率            │
├─────────────────────────────────────────────────────┤
│   传统方式      OpenViking       已节省             │
│   23.3M         19.2M           4.1M               │
└─────────────────────────────────────────────────────┘
```

## ⚙️ 高级选项

### 自定义配置文件位置

```bash
export OPENVIKING_CONFIG_FILE="/path/to/your/ov.conf"
./install-openviking.sh
```

### 使用本地 OpenViking 源码

```bash
# 先安装源码版本
cd /path/to/OpenViking
pip install -e .

# 然后运行安装脚本
./install-openviking.sh
```

### 使用其他模型提供商

编辑 `~/.openviking/ov.conf`：

```json
{
  "embedding": {
    "provider": "volcengine",  // 改为火山引擎
    "model": "doubao-embedding-vision-250615"
  },
  "vlm": {
    "provider": "volcengine",
    "model": "doubao-seed-1-8-251228"
  }
}
```

## 📊 验证安装

```bash
# 检查 OpenViking
python3 -c "import openviking; print(openviking.__version__)"

# 检查插件
ls ~/.openclaw/extensions/memory-openviking/

# 检查配置
cat ~/.openviking/ov.conf

# 检查 OpenClaw 配置
openclaw config get plugins.enabled
openclaw config get plugins.slots.memory
```

## 🆘 获取帮助

如果安装过程中遇到问题：

1. 查看错误日志
2. 检查网络连接
3. 确认 API Key 有效
4. 查看相关文档
5. 联系技术支持

---

_最后更新：2026-02-28_
