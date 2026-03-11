# 🦐 OpenViking 一键集成包

完整的 OpenViking 记忆层集成解决方案，包含源码修改和一键安装脚本。

## 📦 包含内容

### 1. 一键安装脚本
- **文件**: `scripts/install-openviking.sh`
- **功能**: 自动安装 OpenViking 和 OpenClaw 插件
- **使用**: `./scripts/install-openviking.sh`

### 2. Dashboard 源码修改
- **位置**: `openclaw-src/ui/src/ui/views/`
- **文件**: 
  - `usage-render-overview.ts` - 添加统计组件
  - `usage.ts` - 集成到页面
- **效果**: Usage 页面显示粉红色 Token 节省卡片

### 3. Token 统计面板
- **API**: `scripts/openclaw_stats_api.py`
- **页面**: `scripts/openclaw_stats.html`
- **启动**: `scripts/start-openclaw-stats.sh`
- **访问**: http://127.0.0.1:8081/

### 4. Dashboard 注入脚本
- **文件**: `scripts/openclaw-dashboard-userscript.js`
- **功能**: Tampermonkey 脚本，自动注入统计卡片
- **使用**: 安装 Tampermonkey 后粘贴脚本

## 🚀 快速开始

### 方案 A: 使用一键安装脚本（推荐）

```bash
# 1. 执行安装脚本
/home/chaser/.openclaw/workspace/scripts/install-openviking.sh

# 2. 按提示输入 DashScope API Key

# 3. 重启 OpenClaw
openclaw gateway restart

# 4. 访问 Usage 页面
# http://127.0.0.1:18789/?tab=usage
```

### 方案 B: 使用 Userscript（无需编译）

```bash
# 1. 安装 Tampermonkey 浏览器扩展
# Chrome: https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo
# Firefox: https://addons.mozilla.org/firefox/addon/tampermonkey/

# 2. 创建新脚本，粘贴以下内容
cat /home/chaser/.openclaw/workspace/scripts/openclaw-dashboard-userscript.js | xclip -selection clipboard

# 3. 保存后访问 Dashboard
# http://127.0.0.1:18789/
```

### 方案 C: 编译源码（完整集成）

```bash
# 1. 安装 OpenViking（使用一键脚本）
./scripts/install-openviking.sh

# 2. 编译修改后的源码
cd openclaw-src
pnpm install
pnpm build:ui

# 3. 部署编译文件
cp -r dist/control-ui/* ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/

# 4. 重启 Gateway
openclaw gateway restart
```

## 📊 效果预览

### Dashboard Usage 页面

访问 `http://127.0.0.1:18789/?tab=usage` 可以看到：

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

访问 `http://127.0.0.1:8081/` 可以看到：

```
┌─────────────────────────────────────────────────────┐
│  🦐 OpenClaw Token 使用统计                           │
├─────────────────────────────────────────────────────┤
│  📊 总 Token 消耗    🎯 OpenViking 节省   📈 平均每次  │
│     23.7M           4.3M (17.5%)       44k         │
│   536 次 API 调用      节省率          4 个会话      │
└─────────────────────────────────────────────────────┘
```

## 📁 文件结构

```
/home/chaser/.openclaw/workspace/
├── scripts/
│   ├── install-openviking.sh              # 一键安装脚本 ⭐
│   ├── README_INSTALL.md                  # 安装文档
│   ├── openclaw_stats_api.py              # 统计 API
│   ├── openclaw_stats.html                # 统计页面
│   ├── start-openclaw-stats.sh            # 启动脚本
│   ├── openclaw-dashboard-userscript.js   # Userscript
│   ├── README_DASHBOARD_INJECTION.md      # 注入指南
│   ├── MODIFY_OPENCLAW_SOURCE.md          # 源码修改方案
│   └── SOURCE_MODIFICATION_COMPLETE.md    # 修改完成说明
│
├── openclaw-src/                          # OpenClaw 源码
│   └── ui/src/ui/views/
│       ├── usage-render-overview.ts       # 已修改 ✅
│       └── usage.ts                        # 已修改 ✅
│
└── openviking-src/                        # OpenViking 源码
    └── examples/openclaw-memory-plugin/   # OpenClaw 插件
```

## 🔧 配置说明

### DashScope API Key

获取方式：
1. 访问 https://dashscope.console.aliyun.com/
2. 注册/登录阿里云账号
3. 创建 API Key
4. 复制 Key 到安装脚本

模型配置（已预设）：
- **Embedding**: `text-embedding-v4` (1024 维)
- **VLM**: `dashscope/qwen-plus`
- **API Base**: https://dashscope.aliyuncs.com/compatible-mode/v1

### OpenViking 配置

配置文件位置：`~/.openviking/ov.conf`

```json
{
  "embedding": {
    "model": "text-embedding-v4",
    "dimension": 1024,
    "provider": "openai"
  },
  "vlm": {
    "model": "dashscope/qwen-plus",
    "provider": "litellm"
  }
}
```

### OpenClaw 插件配置

```bash
# 查看当前配置
openclaw config get plugins.enabled
openclaw config get plugins.slots.memory

# 如果需要重新配置
openclaw config set plugins.enabled true
openclaw config set plugins.slots.memory memory-openviking
```

## 📈 Token 节省原理

### 三层上下文结构

| 层级 | 名称 | Token 用量 | 用途 |
|------|------|-----------|------|
| L0 | Abstract | ~100 | 快速筛选 |
| L1 | Overview | ~2k | 规划决策 |
| L2 | Details | 完整 | 深度阅读 |

### 节省计算

```
传统 RAG: 5 个文档 × 4k tokens = 20k tokens
OpenViking: L0 + L1 + 20% L2 = ~6k tokens
节省率：(20k - 6k) / 20k = 70%
```

### 实际数据

根据当前 OpenClaw 使用情况：
- **总会话**: 4
- **API 调用**: 536 次
- **总 Token**: 23.7M
- **已节省**: 4.3M tokens (17.5%)

## 🐛 故障排查

### 安装脚本执行失败

```bash
# 检查权限
chmod +x scripts/install-openviking.sh

# 检查 Python
python3 --version

# 检查 pip
python3 -m pip --version
```

### Dashboard 不显示统计卡片

```bash
# 检查插件是否启用
openclaw config get plugins.slots.memory

# 如果是 memory-core，需要重新配置
openclaw config set plugins.slots.memory memory-openviking

# 重启 Gateway
openclaw gateway restart
```

### 统计面板无法访问

```bash
# 检查服务器是否运行
pgrep -f openclaw_stats_api.py

# 启动服务器
./scripts/start-openclaw-stats.sh

# 检查端口
netstat -tlnp | grep 8081
```

## 📚 相关文档

### 安装文档
- [一键安装脚本说明](./scripts/README_INSTALL.md)
- [Dashboard 注入指南](./scripts/README_DASHBOARD_INJECTION.md)

### 技术文档
- [OpenViking 集成指南](./scripts/OPENVIKING_INTEGRATION.md)
- [源码修改说明](./scripts/SOURCE_MODIFICATION_COMPLETE.md)
- [Token 统计面板](./scripts/README_OPENCLAW_STATS.md)

### 测试文档
- [OpenViking 测试报告](./scripts/OPENVIKING_TEST_REPORT.md)

## 🎯 下一步

### 立即执行

```bash
# 1. 运行一键安装脚本
./scripts/install-openviking.sh

# 2. 重启 OpenClaw
openclaw gateway restart

# 3. 访问 Dashboard
# http://127.0.0.1:18789/?tab=usage
```

### 可选操作

- **编译源码**: 将修改应用到 Dashboard（需要 Node.js 和 pnpm）
- **使用 Userscript**: 无需编译，立即生效
- **启动统计面板**: 查看详细的 Token 使用统计

## 📞 获取帮助

如果遇到问题：

1. 查看故障排查部分
2. 检查相关文档
3. 查看日志文件
4. 联系技术支持

---

_集成包版本：1.0_
_最后更新：2026-02-28_
