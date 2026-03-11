# 🦐 OpenViking Token 统计面板

实时监控 OpenViking 记忆层的 Token 使用情况和节省效果。

## 🚀 快速启动

```bash
# 启动服务器
/home/chaser/.openclaw/workspace/scripts/start-token-stats.sh

# 或者手动启动
cd /home/chaser/.openclaw/workspace/scripts
python3 token_stats_api.py 8080
```

## 📊 访问页面

启动后访问：**http://127.0.0.1:8080/**

## 📡 API 端点

| 端点 | 说明 |
|------|------|
| `GET /api/stats` | 完整统计信息 |
| `GET /api/savings` | Token 节省数据 |
| `GET /api/memories` | 记忆统计 |
| `GET /api/layers` | 上下文层统计 |

## 📈 功能特性

### Token 节省计算

面板使用以下算法计算 Token 节省：

**传统 RAG 方式：**
- 每次检索加载 5 个完整文档
- 基准开销：~20,000 tokens

**OpenViking 方式：**
- L0 摘要层：总是加载 (~100 tokens)
- L1 概览层：大部分场景加载 (~2,000 tokens)
- L2 详情层：仅 20% 场景需要
- 目录递归检索：减少 30% 无关文档

**预计节省：50-96%** 🎯

### 上下文分层统计

- **L0 摘要层** (.abstract.md) - 快速相关性判断
- **L1 概览层** (.overview.md) - 规划阶段决策
- **L2 详情层** (完整文件) - 深度阅读

### 记忆统计

- 总记忆数
- 偏好设置 (preferences)
- 实体记忆 (entities)
- 事件记忆 (events)
- 最近修改的记忆文件

## 📸 页面预览

页面包含：

1. **Token 节省概览** - 大号显示节省百分比
2. **上下文分层卡片** - L0/L1/L2 文件数和 Token 分布
3. **记忆统计卡片** - 记忆数量和最近文件
4. **分类详情表格** - 按类别统计各层数据

## 🛠️ 管理命令

```bash
# 启动
/home/chaser/.openclaw/workspace/scripts/start-token-stats.sh

# 停止
pkill -f token_stats_api.py

# 查看状态
pgrep -f token_stats_api.py && echo "运行中" || echo "未运行"

# 查看日志
tail -f /tmp/token_stats.log

# 测试 API
curl http://127.0.0.1:8080/api/savings
```

## 📊 示例输出

```json
{
  "traditional_tokens": 20000,
  "openviking_tokens": 674,
  "saved_tokens": 19326,
  "savings_percent": 96.63,
  "layers": {
    "total_files": 28,
    "l0_files": 14,
    "l1_files": 14,
    "l2_files": 0,
    "l0_tokens": 410,
    "l1_tokens": 553,
    "l2_tokens": 0
  }
}
```

## 🔧 自定义

### 修改端口

```bash
python3 token_stats_api.py 9000  # 使用 9000 端口
```

### 修改数据路径

编辑 `token_stats_api.py`，修改：

```python
data_path = Path.home() / '.openviking' / 'data'
# 改为：
data_path = Path('/your/custom/path')
```

## 📝 注意事项

1. **自动刷新** - 页面每 30 秒自动刷新数据
2. **后台运行** - 使用 `nohup` 后台运行，关闭终端不影响服务
3. **日志文件** - 日志保存在 `/tmp/token_stats.log`
4. **端口占用** - 默认使用 8080 端口，如被占用请修改

## 🐛 故障排查

| 问题 | 解决方案 |
|------|---------|
| 页面无法访问 | 检查服务器是否运行：`pgrep -f token_stats_api.py` |
| 端口被占用 | 修改端口或停止占用进程：`lsof -ti:8080 \| xargs kill` |
| 数据显示 0 | 检查 OpenViking 数据路径是否正确 |
| API 返回错误 | 查看日志：`tail /tmp/token_stats.log` |

---

_最后更新：2026-02-28_
