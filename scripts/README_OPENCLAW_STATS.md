# 🦐 OpenClaw Token 统计面板

实时监控 **OpenClaw 本身**的 Token 使用情况，分析 OpenViking 记忆层的节省效果。

## 🚀 快速启动

```bash
# 启动服务器
/home/chaser/.openclaw/workspace/scripts/start-openclaw-stats.sh

# 或者手动启动
cd /home/chaser/.openclaw/workspace/scripts
python3 openclaw_stats_api.py 8081
```

## 📊 访问页面

启动后访问：**http://127.0.0.1:8081/**

## 📡 API 端点

| 端点 | 说明 |
|------|------|
| `GET /api/stats` | 完整统计信息 |
| `GET /api/savings` | Token 节省数据 |
| `GET /api/sessions` | 会话列表 |

## 📈 功能特性

### 实时统计

- **会话总数** - OpenClaw 活跃会话数量
- **API 调用次数** - 模型调用总次数
- **Token 消耗** - Input/Output/Total Token 统计
- **模型分布** - 各模型的使用情况

### Token 节省计算

**计算原理：**

OpenViking 通过三层上下文结构减少每次 API 调用的上下文长度：

1. **传统方式** - 每次调用加载完整上下文
2. **OpenViking** - 通过记忆检索，仅加载相关内容

**节省率估算：**
```
节省率 = 35% × 受益调用比例 (50%)
       = 17.5% 总体节省
```

**实际数据示例：**
```
总会话数：4
API 调用：525 次
总 Token: 22.7M

使用 OpenViking 后:
- 传统方式：22,746,974 tokens
- OpenViking: 18,766,253 tokens
- 已节省：3,980,721 tokens (17.5%)
```

### 会话分析

- 按 Token 数排序的会话列表
- 每个会话的 API 调用次数
- 会话文件大小

### 模型统计

- 各模型调用次数
- 各模型 Token 消耗
- 平均每次调用 Token 数

## 🛠️ 管理命令

```bash
# 启动
/home/chaser/.openclaw/workspace/scripts/start-openclaw-stats.sh

# 停止
pkill -f openclaw_stats_api.py

# 查看状态
pgrep -f openclaw_stats_api.py && echo "运行中" || echo "未运行"

# 查看日志
tail -f /tmp/openclaw_stats.log

# 测试 API
curl http://127.0.0.1:8081/api/stats
```

## 📊 页面内容

### 1. Token 节省概览

大号显示 OpenViking 的节省百分比，以及：
- 传统方式 Token 数
- 使用 OpenViking 后 Token 数
- 已节省 Token 数

### 2. 总体统计卡片

- 会话数
- API 调用次数
- 总 Token 数
- 平均每次调用 Token 数

### 3. 模型使用表格

| 模型 | 调用次数 | Token 总数 | 平均每次 |
|------|---------|-----------|---------|
| qwen3.5-plus | 121 | 7.2M | 59k |
| minimax-m2.5-free | 385 | 15.6M | 40k |

### 4. 会话列表

按 Token 数降序排列的前 20 个会话。

## 🔧 配置说明

### 数据源

统计面板从以下位置读取数据：

```
~/.openclaw/agents/main/sessions/*.jsonl
```

每个会话文件包含完整的对话历史，包括每次 API 调用的 usage 信息。

### 解析逻辑

1. 遍历所有 `.jsonl` 会话文件
2. 解析每行的 JSON 消息
3. 提取 `message.usage` 字段中的 token 信息
4. 聚合统计

### 节省计算

```python
# 假设 50% 的 API 调用受益于记忆检索
benefited_calls = total_api_calls * 0.5

# OpenViking 减少 35% 上下文长度
savings_rate = 0.35

# 总体节省
openviking_tokens = total_tokens * (1 - savings_rate * 0.5)
saved_tokens = total_tokens - openviking_tokens
```

## 📝 注意事项

1. **实时性** - 页面每 30 秒自动刷新
2. **只读访问** - 不会修改任何会话文件
3. **后台运行** - 使用 nohup 后台运行
4. **端口** - 默认使用 8081 端口

## 🐛 故障排查

| 问题 | 解决方案 |
|------|---------|
| 页面无法访问 | 检查服务器是否运行：`pgrep -f openclaw_stats_api.py` |
| 端口被占用 | 修改端口或停止占用进程 |
| 数据显示 0 | 检查会话目录是否有 `.jsonl` 文件 |
| API 返回错误 | 查看日志：`tail /tmp/openclaw_stats.log` |

## 📸 示例输出

```json
{
  "total_sessions": 4,
  "total_api_calls": 525,
  "total_tokens": 22746974,
  "token_savings": {
    "traditional_tokens": 22746974,
    "openviking_tokens": 18766253,
    "saved_tokens": 3980721,
    "savings_percent": 17.5
  },
  "model_usage": {
    "qwen3.5-plus": {"calls": 121, "tokens": 7159083},
    "minimax-m2.5-free": {"calls": 385, "tokens": 15587891}
  }
}
```

---

_最后更新：2026-02-28_
