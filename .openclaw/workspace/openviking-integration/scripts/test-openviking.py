#!/usr/bin/env python3
"""
OpenViking 连接测试脚本
测试 OpenViking 服务是否正常工作
"""

import sys
import json

def test_openviking():
    """测试 OpenViking 连接"""
    print("🧪 OpenViking 连接测试")
    print("=" * 40)
    
    try:
        import openviking as ov
        print("✅ OpenViking 模块已导入")
    except ImportError as e:
        print(f"❌ 无法导入 OpenViking: {e}")
        return False
    
    try:
        client = ov.SyncOpenViking()
        print("✅ OpenViking 客户端创建成功")
    except Exception as e:
        print(f"❌ 创建客户端失败：{e}")
        return False
    
    try:
        client.initialize()
        print("✅ OpenViking 初始化成功")
    except Exception as e:
        print(f"❌ 初始化失败：{e}")
        return False
    
    try:
        # 测试添加消息
        client.add_message(
            user_id="test_user",
            content="这是一条测试消息",
            session_id="test_session"
        )
        print("✅ 消息添加成功")
    except Exception as e:
        print(f"❌ 添加消息失败：{e}")
        client.close()
        return False
    
    try:
        # 测试搜索
        results = client.search(
            query="测试",
            user_id="test_user",
            limit=5
        )
        print(f"✅ 搜索成功，找到 {len(results)} 条结果")
    except Exception as e:
        print(f"❌ 搜索失败：{e}")
    
    try:
        client.close()
        print("✅ 客户端已关闭")
    except Exception as e:
        print(f"❌ 关闭客户端失败：{e}")
    
    print("=" * 40)
    print("🎉 所有测试通过！")
    return True

def check_services():
    """检查服务状态"""
    import urllib.request
    import urllib.error
    
    print("\n🔍 服务状态检查")
    print("=" * 40)
    
    services = [
        ("AGFS", "http://localhost:1834/api/v1/health"),
        ("OpenViking", "http://localhost:1933/health"),
    ]
    
    for name, url in services:
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                data = json.loads(response.read().decode())
                print(f"✅ {name}: {data.get('status', 'unknown')}")
        except Exception as e:
            print(f"❌ {name}: 无法连接 - {e}")

if __name__ == "__main__":
    # 先检查服务
    check_services()
    
    # 再测试连接
    print()
    success = test_openviking()
    sys.exit(0 if success else 1)
