// ==UserScript==
// @name         OpenClaw Token 节省统计
// @namespace    http://tampermonkey.net/
// @version      1.0
// @description  在 OpenClaw Dashboard 中显示 OpenViking Token 节省数据
// @author       大虾 🦐
// @match        http://127.0.0.1:18789/*
// @match        http://localhost:18789/*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';

    // 定时检查并注入统计组件
    const injectStats = async () => {
        // 查找主内容区域
        const app = document.querySelector('openclaw-app');
        if (!app || !app.shadowRoot) return;

        const mainContent = app.shadowRoot.querySelector('[class*="main"]') ||
                           app.shadowRoot.querySelector('[class*="content"]') ||
                           app.shadowRoot.querySelector('main');

        if (!mainContent) return;

        // 检查是否已注入
        if (document.getElementById('openclaw-token-stats')) return;

        try {
            // 获取 Token 数据
            const response = await fetch('http://127.0.0.1:8081/api/stats');
            const data = await response.json();

            // 创建统计卡片
            const statsDiv = document.createElement('div');
            statsDiv.id = 'openclaw-token-stats';
            statsDiv.style.cssText = `
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                color: white;
                padding: 25px;
                border-radius: 15px;
                margin: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            `;

            const savings = data.token_savings;

            statsDiv.innerHTML = `
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 20px;">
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
                            已节省 ${formatNumber(savings.saved_tokens)} tokens
                        </div>
                    </div>
                </div>
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-top: 20px; background: rgba(255,255,255,0.2); padding: 15px; border-radius: 10px;">
                    <div style="text-align: center;">
                        <div style="font-size: 1.8em; font-weight: bold;">${formatNumber(savings.traditional_tokens)}</div>
                        <div style="font-size: 0.85em; opacity: 0.9;">传统方式</div>
                    </div>
                    <div style="text-align: center;">
                        <div style="font-size: 1.8em; font-weight: bold;">${formatNumber(savings.openviking_tokens)}</div>
                        <div style="font-size: 0.85em; opacity: 0.9;">OpenViking</div>
                    </div>
                    <div style="text-align: center;">
                        <div style="font-size: 1.8em; font-weight: bold; color: #4ade80;">${formatNumber(savings.saved_tokens)}</div>
                        <div style="font-size: 0.85em; opacity: 0.9;">已节省</div>
                    </div>
                </div>
                <div style="text-align: center; margin-top: 15px; font-size: 0.85em; opacity: 0.8;">
                    📊 总会话：${data.total_sessions} | API 调用：${formatNumber(data.total_api_calls)} | 
                    总 Token: ${formatNumber(data.total_tokens)}
                </div>
            `;

            // 插入到页面顶部
            mainContent.insertBefore(statsDiv, mainContent.firstChild);
        } catch (error) {
            console.error('OpenClaw Token Stats 加载失败:', error);
        }
    };

    // 格式化数字
    function formatNumber(num) {
        if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
        if (num >= 1000) return (num / 1000).toFixed(0) + 'k';
        return num.toLocaleString();
    }

    // 页面加载后注入
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', injectStats);
    } else {
        injectStats();
    }

    // 每 30 秒刷新一次
    setInterval(injectStats, 30000);
})();
