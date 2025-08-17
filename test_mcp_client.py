#!/usr/bin/env python3
"""
MCP服务器测试客户端
演示如何正确调用MCP服务
"""

import json
import requests
from retirement_calculator import RetirementMCPService

def test_mcp_service_directly():
    """直接测试MCP服务类"""
    print("=" * 60)
    print("直接测试MCP服务类")
    print("=" * 60)
    
    service = RetirementMCPService()
    
    # 测试用例1：男性1990年出生
    print("\n测试用例1: 男性1990年出生")
    params = {"gender": "male", "birth_year": 1990, "is_cadre": False}
    result = service.get_retirement_age(params)
    print(f"参数: {params}")
    print(f"结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试用例2：女性1985年干部
    print("\n测试用例2: 女性1985年干部")
    params = {"gender": "female", "birth_year": 1985, "is_cadre": True}
    result = service.get_retirement_info(params)
    print(f"参数: {params}")
    print(f"结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试用例3：养老金计算
    print("\n测试用例3: 养老金计算")
    params = {"gender": "male", "birth_year": 1990, "is_cadre": False, "monthly_salary": 8000}
    result = service.get_pension_details(params)
    print(f"参数: {params}")
    print(f"结果: {json.dumps(result, ensure_ascii=False, indent=2)}")

def test_mcp_protocol():
    """测试MCP协议格式"""
    print("\n" + "=" * 60)
    print("MCP协议格式示例")
    print("=" * 60)
    
    # MCP协议请求格式示例
    mcp_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "calculate_retirement_age",
            "arguments": {
                "gender": "male",
                "birth_year": 1990,
                "is_cadre": False
            }
        }
    }
    
    print("MCP协议请求格式:")
    print(json.dumps(mcp_request, ensure_ascii=False, indent=2))
    
    print("\n注意: MCP服务器需要专门的客户端来发送这种格式的请求")
    print("普通用户建议使用以下方式:")

def show_user_friendly_options():
    """显示用户友好的使用方式"""
    print("\n" + "=" * 60)
    print("用户友好的使用方式")
    print("=" * 60)
    
    print("\n1. 交互式测试 (推荐)")
    print("   python interactive_test.py")
    print("   - 可以直接输入参数进行测试")
    print("   - 支持自定义测试用例")
    
    print("\n2. 自动化测试")
    print("   python test_retirement.py")
    print("   - 运行预设的测试用例")
    print("   - 验证所有功能")
    
    print("\n3. Web界面")
    print("   python web_interface.py")
    print("   - 浏览器访问 http://localhost:5000")
    print("   - 图形化界面操作")
    
    print("\n4. 启动脚本")
    print("   start_services.bat (Windows)")
    print("   start_services.ps1 (PowerShell)")
    print("   - 提供菜单选择")

def main():
    """主函数"""
    print("MCP服务器使用指南")
    print("=" * 60)
    
    print("\n当前状态: MCP服务器正在运行")
    print("注意: 不要在MCP服务器窗口中直接输入文本")
    print("服务器正在等待JSON-RPC格式的请求")
    
    # 测试MCP服务
    test_mcp_service_directly()
    
    # 显示MCP协议信息
    test_mcp_protocol()
    
    # 显示用户友好的选项
    show_user_friendly_options()
    
    print("\n" + "=" * 60)
    print("总结")
    print("=" * 60)
    print("MCP服务器是一个后台服务，用于AI系统集成")
    print("普通用户建议使用交互式测试或Web界面")
    print("=" * 60)

if __name__ == "__main__":
    main()
