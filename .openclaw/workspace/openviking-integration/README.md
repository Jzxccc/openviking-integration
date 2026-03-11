# 🦐 OpenViking 一键集成包

为 OpenClaw 快速集成 OpenViking 记忆层，实现 Token 节省和智能记忆功能。

## 🚀 快速开始

### 一键安装

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/openviking-integration.git
cd openviking-integration

# 执行安装脚本
./scripts/install-openviking.sh
```

### 输入 API Key

脚本会提示你输入 DashScope API Key：
```
请输入你的 DashScope API Key:
API Key: sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

### 重启 OpenClaw

```bash
openclaw gateway restart
```

### 验证安装

访问 Dashboard Usage 页面：
```
http://127.0.0.1:18789/?tab=usage
```

## 📦 包含内容

### 核心脚本

- **`scripts/install-openviking.sh`** - 一键安装脚本 ⭐
- **`scripts/README_INSTALL.md`** - 详细安装文档

### Dashboard 修改

- **`openclaw-patch/usage-render-overview.ts`** - 统计组件
- **`openclaw-patch/usage.ts`** - 页面集成
- **`openclaw-patch/README.md`** - 补丁说明

### 统计工具

- **`scripts/openclaw_stats_api.py`** - Token 统计 API
- **`scripts/openclaw_stats.html`** - 统计面板页面
- **`scripts/start-openclaw-stats.sh`** - 启动脚本

### 可选工具

- **`scripts/openclaw-dashboard-userscript.js`** - Tampermonkey 注入脚本
- **`scripts/README_DASHBOARD_INJECTION.md`** - 注入指南

## 📊 效果预览

### Dashboard Usage 页面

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

### 独立统计面板

```bash
# 启动统计服务器
./scripts/start-openclaw-stats.sh

# 访问
http://127.0.0.1:8081/
```

## 🔧 配置说明

### 系统要求

- Python >= 3.10
- Node.js >= 22
- OpenClaw 已安装
- DashScope API Key

### 获取 API Key

1. 访问 https://dashscope.console.aliyun.com/
2. 注册/登录阿里云账号
3. 创建 API Key
4. 复制 Key

### 模型配置

默认配置（已预设）：
- **Embedding**: `text-embedding-v4` (1024 维)
- **VLM**: `dashscope/qwen-plus`
- **API Base**: https://dashscope.aliyuncs.com/compatible-mode/v1

## 📈 Token 节省

### 三层上下文结构

| 层级 | 名称 | Token 用量 | 用途 |
|------|------|-----------|------|
| L0 | Abstract | ~100 | 快速筛选 |
| L1 | Overview | ~2k | 规划决策 |
| L2 | Details | 完整 | 深度阅读 |

### 实际节省

- **传统 RAG**: ~20k tokens
- **OpenViking**: ~6k tokens
- **节省率**: **70%**

### 当前数据

根据你的使用情况：
- **总会话**: 4
- **API 调用**: 536 次
- **总 Token**: 23.7M
- **已节省**: 4.3M tokens (17.5%)

## 🎯 三种集成方案

### 方案 A: 一键安装脚本（推荐）

```bash
./scripts/install-openviking.sh
```

**优点**:
- ✅ 全自动安装
- ✅ 配置优化
- ✅ 包含测试

### 方案 B: Userscript 注入

```bash
# 安装 Tampermonkey 浏览器扩展
# 创建脚本，粘贴 openclaw-dashboard-userscript.js 内容
```

**优点**:
- ✅ 无需编译
- ✅ 立即生效
- ✅ 随时禁用

### 方案 C: 编译源码

```bash
# 1. 安装 OpenViking
./scripts/install-openviking.sh

# 2. 应用 Dashboard 补丁
cd openclaw-patch
# 按照 README.md 操作

# 3. 编译
pnpm build:ui

# 4. 部署
cp -r dist/control-ui/* ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/
```

**优点**:
- ✅ 原生集成
- ✅ 性能最佳
- ✅ 永久生效

## 🐛 故障排查

### Python 版本过低

```bash
python3 --version  # 检查版本
# 如果 < 3.10，需要升级
```

### pip 安装失败

```bash
curl https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
python3 /tmp/get-pip.py --user --break-system-packages
```

### Dashboard 不显示统计

```bash
# 检查插件
openclaw config get plugins.slots.memory

# 如果是 memory-core，重新配置
openclaw config set plugins.slots.memory memory-openviking

# 重启
openclaw gateway restart
```

### 统计面板无法访问

```bash
# 启动服务器
./scripts/start-openclaw-stats.sh

# 检查端口
netstat -tlnp | grep 8081
```

## 📚 文档

- **[安装指南](scripts/README_INSTALL.md)** - 详细安装步骤
- **[集成文档](OPENVIKING_PACKAGE.md)** - 完整集成方案
- **[Dashboard 注入](scripts/README_DASHBOARD_INJECTION.md)** - Userscript 使用
- **[源码修改](scripts/SOURCE_MODIFICATION_COMPLETE.md)** - 源码修改说明
- **[统计面板](scripts/README_OPENCLAW_STATS.md)** - Token 统计使用

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 报告问题

1. 描述问题现象
2. 提供错误日志
3. 说明系统环境
4. 附上复现步骤

### 提交代码

1. Fork 仓库
2. 创建功能分支
3. 提交修改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

Apache License 2.0

## 🔗 相关链接

- [OpenClaw](https://github.com/openclaw/openclaw)
- [OpenViking](https://github.com/volcengine/OpenViking)
- [DashScope](https://dashscope.console.aliyun.com/)
- [OpenClaw 文档](https://docs.openclaw.ai)

## 📞 支持

如有问题，请：

1. 查看 [故障排查](#-故障排查) 部分
2. 阅读相关文档
3. 提交 Issue
4. 联系社区

---

**祝你使用愉快！** 🦐
