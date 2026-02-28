#!/usr/bin/env python3
"""
OpenViking 状态检查和记忆查看工具
"""

import os
import sys
import json
from pathlib import Path

def check_env():
    """检查环境变量"""
    api_key = os.environ.get('DASHSCOPE_API_KEY', '')
    if not api_key:
        print("❌ DASHSCOPE_API_KEY 未设置")
        return False
    print(f"✅ DASHSCOPE_API_KEY: {api_key[:8]}...{api_key[-4:]}")
    return True

def check_config():
    """检查配置文件"""
    config_path = Path.home() / '.openviking' / 'ov.conf'
    if not config_path.exists():
        print(f"❌ 配置文件不存在：{config_path}")
        return False
    
    with open(config_path) as f:
        config = json.load(f)
    
    print(f"✅ 配置文件：{config_path}")
    print(f"   - Embedding: {config.get('embedding', {}).get('dense', {}).get('model', 'N/A')}")
    print(f"   - VLM: {config.get('vlm', {}).get('model', 'N/A')}")
    print(f"   - Workspace: {config.get('storage', {}).get('workspace', 'N/A')}")
    return True

def check_openviking():
    """检查 OpenViking 安装"""
    try:
        import openviking
        print(f"✅ OpenViking v{openviking.__version__}")
        return True
    except ImportError:
        print("❌ OpenViking 未安装")
        return False

def list_memories():
    """列出所有记忆"""
    try:
        import openviking as ov
        
        data_path = Path.home() / '.openviking' / 'data'
        if not data_path.exists():
            print("\n⚠️  数据目录不存在（首次运行后会自动创建）")
            return
        
        client = ov.SyncOpenViking(path=str(data_path))
        client.initialize()
        
        print("\n📚 用户记忆:")
        try:
            ls_result = client.ls("viking://user/memories/")
            print(ls_result)
        except Exception as e:
            print(f"   (暂无记忆)")
        
        client.close()
    except Exception as e:
        print(f"❌ 读取记忆失败：{e}")

def search_memories(query):
    """搜索记忆"""
    try:
        import openviking as ov
        
        data_path = Path.home() / '.openviking' / 'data'
        client = ov.SyncOpenViking(path=str(data_path))
        client.initialize()
        
        print(f"\n🔍 搜索：{query}")
        results = client.find(query, target_uri="viking://user/")
        
        if not results.resources:
            print("   未找到相关记忆")
        else:
            for r in results.resources:
                print(f"   - {r.uri} (score: {r.score:.4f})")
        
        client.close()
    except Exception as e:
        print(f"❌ 搜索失败：{e}")

def main():
    print("🦐 OpenViking 状态检查")
    print("=" * 50)
    
    checks = [
        check_env(),
        check_config(),
        check_openviking()
    ]
    
    if all(checks):
        print("\n✅ 所有检查通过！")
        
        if len(sys.argv) > 1 and sys.argv[1] == 'search':
            if len(sys.argv) > 2:
                search_memories(' '.join(sys.argv[2:]))
            else:
                print("用法：openviking-status.py search <查询词>")
        else:
            list_memories()
    else:
        print("\n❌ 部分检查失败，请先修复问题")
        print("\n下一步:")
        print("1. 设置 API Key: export DASHSCOPE_API_KEY=\"your-key\"")
        print("2. 启动 OpenClaw: openclaw gateway")

if __name__ == '__main__':
    main()
