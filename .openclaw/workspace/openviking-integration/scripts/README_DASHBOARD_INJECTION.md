# 🦐 OpenClaw Dashboard Token 统计注入指南

## 问题

OpenClaw Dashboard 是编译后的代码，无法直接修改源码。

## 解决方案：Userscript 注入

通过浏览器扩展（Tampermonkey）在 Dashboard 页面自动注入 Token 统计组件。

---

## 📋 安装步骤

### 1. 安装 Tampermonkey 浏览器扩展

**Chrome/Edge:**
```
https://chrome.google.com/webstore/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo
```

**Firefox:**
```
https://addons.mozilla.org/firefox/addon/tampermonkey/
```

### 2. 创建新脚本

1. 点击浏览器右上角的 Tampermonkey 图标
2. 选择 "添加新脚本" 或 "Create a new script"
3. 删除编辑器中的所有内容

### 3. 粘贴脚本代码

复制以下文件内容并粘贴到编辑器：

```
/home/chaser/.openclaw/workspace/scripts/openclaw-dashboard-userscript.js
```

或者用命令行复制：

```bash
cat /home/chaser/.openclaw/workspace/scripts/openclaw-dashboard-userscript.js | xclip -selection clipboard
```

### 4. 保存脚本

- 按 `Ctrl+S` 或点击 "文件" → "保存"
- 脚本名称会自动填充为 "OpenClaw Token 节省统计"

### 5. 访问 Dashboard

打开浏览器访问：
```
http://127.0.0.1:18789/
```

你应该会在页面顶部看到一个粉红色的统计卡片：

```
┌─────────────────────────────────────────────────────┐
│  🎯 OpenViking Token 节省                             │
│                                      17.5%          │
│                               已节省 4.1M tokens     │
├─────────────────────────────────────────────────────┤
│   传统方式      OpenViking       已节省             │
│   23.3M         19.2M           4.1M               │
├─────────────────────────────────────────────────────┤
│  📊 总会话：4 | API 调用：536 | 总 Token: 23.7M      │
└─────────────────────────────────────────────────────┘
```

---

## 🎨 效果预览

统计卡片特点：

- **渐变背景** - 粉红色渐变，醒目美观
- **大号字体** - 节省率用 3.5em 大字体显示
- **实时数据** - 每 30 秒自动刷新
- **详细信息** - 包含传统方式、OpenViking、已节省对比
- **响应式** - 自动适应不同屏幕尺寸

---

## 🔧 管理脚本

### 启用/禁用脚本

1. 点击 Tampermonkey 图标
2. 在脚本列表中切换开关

### 编辑脚本

1. 点击 Tampermonkey 图标
2. 点击 "OpenClaw Token 节省统计"
3. 修改代码后保存

### 删除脚本

1. 点击 Tampermonkey 图标
2. 点击 "管理面板"
3. 找到 "OpenClaw Token 节省统计"
4. 点击垃圾桶图标

---

## 📊 数据来源

统计面板从本地 API 获取数据：

```
GET http://127.0.0.1:8081/api/stats
```

**确保统计服务器正在运行：**

```bash
# 检查状态
pgrep -f openclaw_stats_api.py && echo "运行中" || echo "未运行"

# 启动服务器
/home/chaser/.openclaw/workspace/scripts/start-openclaw-stats.sh
```

---

## 🐛 故障排查

### 统计卡片不显示

1. **检查服务器** - 确保 `openclaw_stats_api.py` 正在运行
2. **检查控制台** - 按 F12 打开开发者工具，查看是否有错误
3. **检查脚本** - 确认 Tampermonkey 脚本已启用

### 数据显示 0

1. **刷新页面** - 按 Ctrl+R 刷新 Dashboard
2. **检查 API** - 访问 http://127.0.0.1:8081/api/stats 查看原始数据
3. **等待数据** - 新的 API 调用会产生更多数据

### CORS 错误

如果遇到跨域错误，在脚本开头添加：

```javascript
// @connect        127.0.0.1:8081
// @connect        localhost:8081
```

---

## 🔄 自动启动

### 确保统计服务器开机启动

创建 systemd 服务：

```bash
cat > ~/.config/systemd/user/openclaw-stats.service << 'EOF'
[Unit]
Description=OpenClaw Token Stats Server
After=network.target

[Service]
Type=simple
ExecStart=/usr/bin/python3 /home/chaser/.openclaw/workspace/scripts/openclaw_stats_api.py 8081
Restart=always

[Install]
WantedBy=default.target
EOF

systemctl --user enable openclaw-stats.service
systemctl --user start openclaw-stats.service
```

---

## 📝 自定义

### 修改样式

编辑脚本中的 `statsDiv.style.cssText` 部分：

```javascript
// 修改颜色
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

// 修改位置
margin: 10px;
padding: 15px;
```

### 修改刷新间隔

编辑脚本底部的 `setInterval`：

```javascript
// 改为每分钟刷新
setInterval(injectStats, 60000);
```

---

## 🎯 其他方案

如果 Userscript 不适合你，还有以下选择：

### 方案 2: 修改 HTML (不推荐)

```bash
# 备份原文件
cp ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/index.html \
   ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/index.html.bak

# 编辑添加脚本
nano ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/index.html
```

在 `</body>` 前添加 `<script>` 标签注入统计组件。

**缺点：** OpenClaw 更新后会覆盖修改。

### 方案 3: 独立页面

直接访问统计面板：
```
http://127.0.0.1:8081/
```

或者在 Dashboard 中添加一个链接指向统计面板。

---

## 📚 相关文件

- 脚本：`/home/chaser/.openclaw/workspace/scripts/openclaw-dashboard-userscript.js`
- API: `/home/chaser/.openclaw/workspace/scripts/openclaw_stats_api.py`
- 页面：`/home/chaser/.openclaw/workspace/scripts/openclaw_stats.html`
- 启动：`/home/chaser/.openclaw/workspace/scripts/start-openclaw-stats.sh`

---

_最后更新：2026-02-28_
