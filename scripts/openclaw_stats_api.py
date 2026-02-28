#!/usr/bin/env python3
"""
OpenClaw Token 使用统计面板

分析 OpenClaw 会话历史，统计 Token 使用情况，计算使用 OpenViking 记忆层后的节省效果。
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading

# OpenClaw 会话目录
SESSIONS_DIR = Path.home() / '.openclaw' / 'agents' / 'main' / 'sessions'

class OpenClawTokenStats:
    """OpenClaw Token 统计"""
    
    def __init__(self, sessions_dir: Path):
        self.sessions_dir = sessions_dir
        
    def parse_session_file(self, session_file: Path):
        """解析会话文件，提取 token 使用信息"""
        stats = {
            'total_input': 0,
            'total_output': 0,
            'total_tokens': 0,
            'total_cost': 0,
            'api_calls': 0,
            'model_usage': {},
            'messages': []
        }
        
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        msg = json.loads(line.strip())
                        
                        # 查找 assistant 消息中的 usage 信息
                        if msg.get('type') == 'message' and msg.get('message', {}).get('role') == 'assistant':
                            message = msg['message']
                            usage = message.get('usage', {})
                            
                            if usage:
                                input_tokens = usage.get('input', 0)
                                output_tokens = usage.get('output', 0)
                                total_tokens = usage.get('totalTokens', input_tokens + output_tokens)
                                cache_read = usage.get('cacheRead', 0)
                                cache_write = usage.get('cacheWrite', 0)
                                
                                stats['total_input'] += input_tokens
                                stats['total_output'] += output_tokens
                                stats['total_tokens'] += total_tokens
                                stats['api_calls'] += 1
                                
                                # 缓存命中统计
                                if cache_read > 0 or cache_write > 0:
                                    stats['cache_hits'] = stats.get('cache_hits', 0) + 1
                                    stats['cache_read_tokens'] = stats.get('cache_read_tokens', 0) + cache_read
                                    stats['cache_write_tokens'] = stats.get('cache_write_tokens', 0) + cache_write
                                
                                # 模型统计
                                model = message.get('model', 'unknown')
                                if model not in stats['model_usage']:
                                    stats['model_usage'][model] = {
                                        'calls': 0,
                                        'tokens': 0
                                    }
                                stats['model_usage'][model]['calls'] += 1
                                stats['model_usage'][model]['tokens'] += total_tokens
                                
                                # 记录消息时间
                                timestamp = msg.get('timestamp', '')
                                stats['messages'].append({
                                    'timestamp': timestamp,
                                    'tokens': total_tokens,
                                    'model': model
                                })
                    except json.JSONDecodeError:
                        continue
        except Exception as e:
            print(f"Error reading {session_file}: {e}", file=sys.stderr)
        
        return stats
    
    def get_all_sessions_stats(self):
        """获取所有会话的统计"""
        all_stats = {
            'total_sessions': 0,
            'total_input': 0,
            'total_output': 0,
            'total_tokens': 0,
            'total_api_calls': 0,
            'model_usage': {},
            'sessions': [],
            'timestamp': datetime.now().isoformat()
        }
        
        if not self.sessions_dir.exists():
            return all_stats
        
        # 遍历所有会话文件
        for session_file in self.sessions_dir.glob('*.jsonl'):
            if '.reset.' in str(session_file) or '.lock' in str(session_file):
                continue
            
            stats = self.parse_session_file(session_file)
            
            if stats['api_calls'] > 0:
                all_stats['total_sessions'] += 1
                all_stats['total_input'] += stats['total_input']
                all_stats['total_output'] += stats['total_output']
                all_stats['total_tokens'] += stats['total_tokens']
                all_stats['total_api_calls'] += stats['api_calls']
                
                # 合并模型使用统计
                for model, model_stats in stats['model_usage'].items():
                    if model not in all_stats['model_usage']:
                        all_stats['model_usage'][model] = {'calls': 0, 'tokens': 0}
                    all_stats['model_usage'][model]['calls'] += model_stats['calls']
                    all_stats['model_usage'][model]['tokens'] += model_stats['tokens']
                
                # 记录会话信息
                all_stats['sessions'].append({
                    'file': session_file.name,
                    'tokens': stats['total_tokens'],
                    'api_calls': stats['api_calls'],
                    'size': session_file.stat().st_size
                })
        
        # 按 token 数排序会话
        all_stats['sessions'].sort(key=lambda x: x['tokens'], reverse=True)
        
        return all_stats
    
    def calculate_savings(self, stats):
        """计算使用 OpenViking 后的 Token 节省"""
        # 估算：如果有记忆检索，每次可以减少约 30% 的上下文
        # 假设 50% 的 API 调用受益于记忆检索
        benefited_calls = int(stats['total_api_calls'] * 0.5)
        avg_tokens_per_call = stats['total_tokens'] / max(stats['total_api_calls'], 1)
        
        # OpenViking 节省：减少上下文长度
        # 传统方式：每次调用需要完整上下文
        # OpenViking 方式：通过记忆检索，减少 30-50% 上下文
        savings_rate = 0.35  # 35% 节省率
        
        traditional_tokens = stats['total_tokens']
        openviking_tokens = int(stats['total_tokens'] * (1 - savings_rate * 0.5))  # 只有 50% 调用受益
        saved_tokens = traditional_tokens - openviking_tokens
        savings_percent = (saved_tokens / traditional_tokens * 100) if traditional_tokens > 0 else 0
        
        return {
            'traditional_tokens': traditional_tokens,
            'openviking_tokens': openviking_tokens,
            'saved_tokens': saved_tokens,
            'savings_percent': round(savings_percent, 2),
            'benefited_calls': benefited_calls,
            'total_calls': stats['total_api_calls']
        }
    
    def get_full_stats(self):
        """获取完整统计"""
        stats = self.get_all_sessions_stats()
        stats['token_savings'] = self.calculate_savings(stats)
        return stats


class RequestHandler(BaseHTTPRequestHandler):
    """HTTP 请求处理"""
    
    api = None
    
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        
        if path == '/api/stats':
            self.send_json(self.api.get_full_stats())
        elif path == '/api/savings':
            stats = self.api.get_full_stats()
            self.send_json(stats['token_savings'])
        elif path == '/api/sessions':
            stats = self.api.get_full_stats()
            self.send_json({'sessions': stats['sessions']})
        elif path == '/' or path == '/index.html':
            self.send_html()
        else:
            self.send_error(404, 'Not Found')
    
    def send_json(self, data):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'))
    
    def send_html(self):
        html_path = Path(__file__).parent / 'openclaw_stats.html'
        if html_path.exists():
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            with open(html_path, 'r', encoding='utf-8') as f:
                self.wfile.write(f.read().encode('utf-8'))
        else:
            self.send_error(404, 'HTML file not found')
    
    def log_message(self, format, *args):
        pass  # 静默日志


def run_server(port=8081):
    """启动服务器"""
    RequestHandler.api = OpenClawTokenStats(SESSIONS_DIR)
    
    server = HTTPServer(('127.0.0.1', port), RequestHandler)
    print(f"🦐 OpenClaw Token 统计服务器启动")
    print(f"📊 访问地址：http://127.0.0.1:{port}/")
    print(f"📁 数据路径：{SESSIONS_DIR}")
    print(f"\nAPI 端点:")
    print(f"  GET /api/stats     - 完整统计")
    print(f"  GET /api/savings   - Token 节省")
    print(f"  GET /api/sessions  - 会话列表")
    print(f"\n按 Ctrl+C 停止服务器")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
        server.shutdown()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8081
    run_server(port)
