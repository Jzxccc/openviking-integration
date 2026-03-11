# OpenClaw Dashboard Token 统计嵌入方案

## 问题分析

OpenClaw Dashboard 是编译后的代码 (`dist/control-ui/assets/index-*.js`)，无法直接修改源码。

## 解决方案

### 方案 1: 创建扩展脚本 (推荐)

通过浏览器扩展或 Userscript 在 Dashboard 页面注入 Token 统计组件。

**步骤:**

1. 创建 Tampermonkey/Greasemonkey 脚本
2. 在 Dashboard 页面加载时注入统计组件
3. 从本地 API 获取 Token 数据

**脚本示例:**

```javascript
// ==UserScript==
// @name         OpenClaw Token Stats
// @match        http://127.0.0.1:18789/*
// @grant        none
// ==/UserScript==

(async function() {
    const response = await fetch('http://127.0.0.1:8081/api/savings');
    const data = await response.json();
    
    const statsDiv = document.createElement('div');
    statsDiv.innerHTML = `
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); 
                    color: white; padding: 20px; border-radius: 10px; margin: 20px;">
            <h2>🎯 OpenViking Token 节省</h2>
            <div style="font-size: 3em; font-weight: bold;">${data.savings_percent}%</div>
            <div>已节省：${data.saved_tokens.toLocaleString()} tokens</div>
        </div>
    `;
    
    document.querySelector('openclaw-app').shadowRoot.querySelector('.main-content')
        .prepend(statsDiv);
})();
```

### 方案 2: 修改本地 HTML (简单)

直接修改 `index.html` 添加嵌入脚本：

```bash
cp ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/index.html \
   ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/index.html.bak
```

然后在 `</body>` 前添加：

```html
<script>
// 从本地 API 加载 Token 统计
fetch('http://127.0.0.1:8081/api/savings')
  .then(r => r.json())
  .then(data => {
    const div = document.createElement('div');
    div.innerHTML = `...`;
    document.body.prepend(div);
  });
</script>
```

### 方案 3: 使用 OpenClaw 插件系统

创建一个 OpenClaw 插件，通过 `control-ui` 扩展点注入组件。

**插件结构:**

```
~/.openclaw/extensions/dashboard-token-stats/
├── index.ts          # 插件入口
├── package.json
└── web/
    └── stats-widget.js  # 前端组件
```

**index.ts:**

```typescript
import type { OpenClawPluginApi } from "openclaw/plugin-sdk";

export function plugin(api: OpenClawPluginApi) {
  // 注入 Dashboard 扩展
  api.controlUi.inject({
    location: 'overview-top',
    component: 'token-stats-widget'
  });
}
```

## 推荐方案

**使用方案 1 (Userscript)** 最简单：

1. 安装 Tampermonkey 浏览器扩展
2. 创建新脚本，粘贴上面的代码
3. 访问 Dashboard 自动显示 Token 统计

## 数据来源

统计面板 API: `http://127.0.0.1:8081/api/savings`

响应示例:

```json
{
  "traditional_tokens": 23315185,
  "openviking_tokens": 19235027,
  "saved_tokens": 4080158,
  "savings_percent": 17.5
}
```

## 下一步

1. 选择一个方案
2. 如果需要方案 3，我需要查看 OpenClaw 插件系统的文档
3. 或者我可以创建一个独立的 Dashboard 页面，通过 iframe 嵌入到现有 Dashboard

---

_最后更新：2026-02-28_
