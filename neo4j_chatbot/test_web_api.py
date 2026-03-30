"""
Web API 测试脚本 (test_web_api.py)
===================================
测试 Web 界面的所有 API 接口。

运行方式：
    # 先启动 Web 服务器
    python web_app.py

    # 在另一个终端运行测试
    python test_web_api.py
"""

import sys
import io
import requests
import json
import time

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE_URL = "http://localhost:5000"


def test_chat():
    """测试对话接口"""
    print("\n" + "=" * 60)
    print("测试 1: 对话接口 (POST /api/chat)")
    print("=" * 60)

    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={"message": "你好", "session_id": "test_123"},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            print(f"✓ 对话成功")
            print(f"  AI 回复: {data['reply'][:50]}...")
            return True
        else:
            print(f"✗ 对话失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 对话失败: {e}")
        return False


def test_record():
    """测试记录接口"""
    print("\n" + "=" * 60)
    print("测试 2: 记录接口 (POST /api/record)")
    print("=" * 60)

    try:
        response = requests.post(
            f"{BASE_URL}/api/record",
            json={"content": "测试用户在测试公司工作"},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ 记录成功")
                print(f"  实体数量: {data['entity_count']}")
                print(f"  关系数量: {data['relation_count']}")
                if data.get('entities'):
                    print(f"  实体: {', '.join([e['name'] for e in data['entities'][:3]])}")
                return True
            else:
                print(f"✗ 记录失败: {data.get('message')}")
                return False
        else:
            print(f"✗ 记录失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 记录失败: {e}")
        return False


def test_create_file():
    """测试创建文件接口"""
    print("\n" + "=" * 60)
    print("测试 3: 创建文件接口 (POST /api/create_file)")
    print("=" * 60)

    try:
        filename = f"web_test_{int(time.time())}.txt"
        response = requests.post(
            f"{BASE_URL}/api/create_file",
            json={"filename": filename},
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ 创建文件成功")
                print(f"  文件名: {data['filename']}")
                print(f"  路径: {data['path']}")

                # 验证文件是否真的存在
                import os
                if os.path.exists(filename):
                    print(f"✓ 文件确实存在")
                    os.remove(filename)  # 清理测试文件
                    print(f"✓ 测试文件已清理")
                    return True
                else:
                    print(f"✗ 文件不存在")
                    return False
            else:
                print(f"✗ 创建文件失败: {data.get('error')}")
                return False
        else:
            print(f"✗ 创建文件失败: {response.status_code}")
            print(f"  响应: {response.text}")
            return False
    except Exception as e:
        print(f"✗ 创建文件失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_extract():
    """测试提取接口"""
    print("\n" + "=" * 60)
    print("测试 4: 提取接口 (GET /api/extract)")
    print("=" * 60)

    try:
        response = requests.get(
            f"{BASE_URL}/api/extract?limit=10",
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            print(f"✓ 提取成功")
            print(f"  实体数量: {data['entity_count']}")
            print(f"  关系数量: {data['relation_count']}")
            if data.get('entity_by_type'):
                print(f"  实体类型: {', '.join(data['entity_by_type'].keys())}")
            return True
        else:
            print(f"✗ 提取失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 提取失败: {e}")
        return False


def test_stats():
    """测试统计接口"""
    print("\n" + "=" * 60)
    print("测试 5: 统计接口 (GET /api/stats)")
    print("=" * 60)

    try:
        response = requests.get(
            f"{BASE_URL}/api/stats",
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            print(f"✓ 统计成功")
            print(f"  实体数量: {data['entity_count']}")
            print(f"  关系数量: {data['relation_count']}")
            return True
        else:
            print(f"✗ 统计失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 统计失败: {e}")
        return False


def test_clear():
    """测试清空会话接口"""
    print("\n" + "=" * 60)
    print("测试 6: 清空会话接口 (POST /api/clear)")
    print("=" * 60)

    try:
        response = requests.post(
            f"{BASE_URL}/api/clear",
            json={"session_id": "test_123"},
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ 清空会话成功")
                return True
            else:
                print(f"✗ 清空会话失败")
                return False
        else:
            print(f"✗ 清空会话失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 清空会话失败: {e}")
        return False


def check_server():
    """检查服务器是否运行"""
    print("\n" + "=" * 60)
    print("检查 Web 服务器")
    print("=" * 60)

    try:
        response = requests.get(BASE_URL, timeout=5)
        if response.status_code == 200:
            print(f"✓ Web 服务器运行正常")
            print(f"  地址: {BASE_URL}")
            return True
        else:
            print(f"✗ Web 服务器响应异常: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"✗ 无法连接到 Web 服务器")
        print(f"  请先启动服务器: python web_app.py")
        return False
    except Exception as e:
        print(f"✗ 检查失败: {e}")
        return False


def main():
    """主测试流程"""
    print("\n" + "=" * 60)
    print("Neo4j 对话机器人 - Web API 测试")
    print("=" * 60)

    # 检查服务器
    if not check_server():
        print("\n❌ 测试终止：Web 服务器未运行")
        print("\n请先启动服务器：")
        print("  python web_app.py")
        return

    # 运行所有测试
    results = []

    results.append(("对话接口", test_chat()))
    results.append(("记录接口", test_record()))
    results.append(("创建文件接口", test_create_file()))
    results.append(("提取接口", test_extract()))
    results.append(("统计接口", test_stats()))
    results.append(("清空会话接口", test_clear()))

    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    for name, passed in results:
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"  {status}  {name}")

    passed_count = sum(1 for _, p in results if p)
    total_count = len(results)

    print(f"\n总计: {passed_count}/{total_count} 测试通过")

    if passed_count == total_count:
        print("\n✅ 所有测试通过！Web API 工作正常。")
    else:
        print(f"\n⚠️  有 {total_count - passed_count} 个测试失败。")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n测试中断")
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
