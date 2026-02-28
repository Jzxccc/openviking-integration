# OpenClaw Dashboard Usage 页面修改方案

## 目标

在 OpenClaw Dashboard 的 Usage 页面添加 OpenViking Token 节省统计组件。

## 修改文件

### 1. 修改 `usage-render-overview.ts`

在 Usage 页面顶部添加 OpenViking 节省统计卡片。

**文件位置:**
```
/home/chaser/.openclaw/workspace/openclaw-src/ui/src/ui/views/usage-render-overview.ts
```

**添加位置:**
在 `renderUsageInsights` 函数之前添加新的渲染函数。

### 2. 新增组件代码

```typescript
// 添加到 usage-render-overview.ts 文件顶部

interface OpenVikingSavings {
  traditional_tokens: number;
  openviking_tokens: number;
  saved_tokens: number;
  savings_percent: number;
}

async function fetchOpenVikingSavings(): Promise<OpenVikingSavings | null> {
  try {
    const response = await fetch('http://127.0.0.1:8081/api/savings');
    if (!response.ok) throw new Error('Failed to fetch');
    return await response.json();
  } catch (error) {
    console.error('OpenViking stats fetch failed:', error);
    return null;
  }
}

function renderOpenVikingSavings(savings: OpenVikingSavings) {
  const formatNum = (num: number) => {
    if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
    if (num >= 1000) return (num / 1000).toFixed(0) + 'k';
    return num.toLocaleString();
  };

  return html`
    <section class="card" style="
      background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
      color: white;
      margin-bottom: 20px;
      border: none;
      box-shadow: 0 10px 30px rgba(240, 147, 251, 0.3);
    ">
      <div style="
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 20px;
      ">
        <div>
          <h2 style="margin: 0 0 10px 0; font-size: 1.8em;">🎯 OpenViking Token 节省</h2>
          <div style="font-size: 0.9em; opacity: 0.9;">
            通过 OpenViking 记忆层节省的 Token
          </div>
        </div>
        <div style="text-align: right;">
          <div style="font-size: 3.5em; font-weight: bold; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">
            ${savings.savings_percent}%
          </div>
          <div style="font-size: 1.1em; opacity: 0.9;">
            已节省 ${formatNum(savings.saved_tokens)} tokens
          </div>
        </div>
      </div>
      
      <div style="
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 15px;
        margin-top: 20px;
        background: rgba(255,255,255,0.2);
        padding: 15px;
        border-radius: 10px;
      ">
        <div style="text-align: center;">
          <div style="font-size: 1.8em; font-weight: bold;">${formatNum(savings.traditional_tokens)}</div>
          <div style="font-size: 0.85em; opacity: 0.9;">传统方式</div>
        </div>
        <div style="text-align: center;">
          <div style="font-size: 1.8em; font-weight: bold;">${formatNum(savings.openviking_tokens)}</div>
          <div style="font-size: 0.85em; opacity: 0.9;">OpenViking</div>
        </div>
        <div style="text-align: center;">
          <div style="font-size: 1.8em; font-weight: bold; color: #4ade80;">${formatNum(savings.saved_tokens)}</div>
          <div style="font-size: 0.85em; opacity: 0.9;">已节省</div>
        </div>
      </div>
    </section>
  `;
}
```

### 3. 修改 `renderUsage` 函数

在 `usage.ts` 文件中，修改主渲染函数以包含 OpenViking 组件。

**文件位置:**
```
/home/chaser/.openclaw/workspace/openclaw-src/ui/src/ui/views/usage.ts
```

**修改内容:**

```typescript
// 在 renderUsage 函数中，找到渲染主要内容的部分
// 添加 OpenViking 组件（在 loading 检查之后）

// 添加状态管理
const [openVikingSavings, setOpenVikingSavings] = useState<OpenVikingSavings | null>(null);

// 添加 useEffect 获取数据
useEffect(() => {
  const fetchSavings = async () => {
    const savings = await fetchOpenVikingSavings();
    setOpenVikingSavings(savings);
  };
  
  fetchSavings();
  const interval = setInterval(fetchSavings, 30000); // 每 30 秒刷新
  return () => clearInterval(interval);
}, []);

// 在返回的 HTML 中添加组件
return html`
  ${openVikingSavings ? renderOpenVikingSavings(openVikingSavings) : nothing}
  
  <!-- 原有的 Usage 页面内容 -->
  <section class="card">
    ...
  </section>
`;
```

## 实施步骤

### 步骤 1: 备份原文件

```bash
cd /home/chaser/.openclaw/workspace/openclaw-src

# 备份文件
cp ui/src/ui/views/usage-render-overview.ts ui/src/ui/views/usage-render-overview.ts.bak
cp ui/src/ui/views/usage.ts ui/src/ui/views/usage.ts.bak
```

### 步骤 2: 修改文件

使用文本编辑器修改上述两个文件，添加上面的代码。

### 步骤 3: 重新编译

```bash
cd /home/chaser/.openclaw/workspace/openclaw-src

# 安装依赖（如果需要）
pnpm install

# 编译 UI
pnpm build:ui

# 或者编译整个项目
pnpm build
```

### 步骤 4: 部署编译后的文件

```bash
# 复制编译后的文件到 OpenClaw 安装目录
cp -r dist/control-ui/* ~/.npm-global/lib/node_modules/openclaw/dist/control-ui/

# 重启 OpenClaw Gateway
openclaw gateway restart
```

### 步骤 5: 验证

访问 Dashboard 的 Usage 页面：
```
http://127.0.0.1:18789/?tab=usage
```

应该能在页面顶部看到粉红色的 OpenViking Token 节省卡片。

## 替代方案：创建扩展插件

如果不想修改源码，可以创建一个 OpenClaw 插件：

### 插件结构

```
~/.openclaw/extensions/usage-openviking-stats/
├── index.ts
├── package.json
└── web/
    └── openviking-widget.ts
```

### 插件代码

```typescript
// index.ts
import type { OpenClawPluginApi } from "openclaw/plugin-sdk";

export function plugin(api: OpenClawPluginApi) {
  // 注入 Usage 页面
  api.controlUi.inject({
    location: 'usage-top',
    component: 'openviking-stats-widget'
  });
}
```

## 当前状态

- ✅ OpenClaw 源码已下载：`/home/chaser/.openclaw/workspace/openclaw-src/`
- ✅ 找到 Usage 页面源文件
- ✅ 设计了统计组件
- ⏳ 等待实施修改

## 下一步

1. 确认是否要修改源码
2. 或者使用 Userscript 方案（无需编译）
3. 或者创建插件方案

---

_最后更新：2026-02-28_
