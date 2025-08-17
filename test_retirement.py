#!/usr/bin/env python3
"""
退休年龄计算服务测试文件
"""

import json
from retirement_calculator import RetirementMCPService, RetirementCalculator

def test_retirement_calculator():
    """测试退休计算器"""
    print("=" * 60)
    print("测试退休年龄计算器")
    print("=" * 60)
    
    calculator = RetirementCalculator()
    
    # 测试用例
    test_cases = [
        {"gender": "male", "birth_year": 1990, "is_cadre": False},
        {"gender": "female", "birth_year": 1985, "is_cadre": True},
        {"gender": "female", "birth_year": 1995, "is_cadre": False},
        {"gender": "male", "birth_year": 1980, "is_cadre": False}
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n测试用例 {i}:")
        print(f"  性别: {case['gender']}")
        print(f"  出生年份: {case['birth_year']}")
        print(f"  是否为干部: {case['is_cadre']}")
        
        try:
            retirement_age = calculator.calculate_retirement_age(
                case['gender'], case['birth_year'], case['is_cadre']
            )
            print(f"  退休年龄: {retirement_age}岁")
            
            retirement_info = calculator.calculate_retirement_info(
                case['birth_year'], case['gender'], case['is_cadre']
            )
            print(f"  当前年龄: {retirement_info.current_age}岁")
            print(f"  距离退休: {retirement_info.years_to_retirement}年")
            print(f"  退休年份: {retirement_info.retirement_year}年")
            print(f"  月养老金: {retirement_info.monthly_pension:.2f}元")
            print(f"  总养老金: {retirement_info.total_pension:.2f}元")
            
        except Exception as e:
            print(f"  错误: {e}")

def test_mcp_service():
    """测试MCP服务"""
    print("\n" + "=" * 60)
    print("测试MCP服务")
    print("=" * 60)
    
    service = RetirementMCPService()
    
    # 测试退休年龄计算
    print("\n1. 测试退休年龄计算:")
    params = {"gender": "male", "birth_year": 1990}
    result = service.get_retirement_age(params)
    print(f"   参数: {params}")
    print(f"   结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试退休信息计算
    print("\n2. 测试退休信息计算:")
    result = service.get_retirement_info(params)
    print(f"   参数: {params}")
    print(f"   结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    
    # 测试错误处理
    print("\n3. 测试错误处理:")
    invalid_params = {"gender": "invalid", "birth_year": 1990}
    result = service.get_retirement_age(invalid_params)
    print(f"   无效参数: {invalid_params}")
    print(f"   错误结果: {json.dumps(result, ensure_ascii=False, indent=2)}")

def test_pension_calculation():
    """测试养老金计算"""
    print("\n" + "=" * 60)
    print("测试养老金计算")
    print("=" * 60)
    
    calculator = RetirementCalculator()
    
    # 不同年龄段的养老金计算
    ages = [25, 35, 45, 55]
    retirement_age = 65
    
    for age in ages:
        monthly_pension = calculator.calculate_monthly_pension(age, retirement_age)
        years_contributed = retirement_age - age
        print(f"\n开始工作年龄: {age}岁")
        print(f"  缴费年限: {years_contributed}年")
        print(f"  月养老金: {monthly_pension:.2f}元")
        print(f"  年养老金: {monthly_pension * 12:.2f}元")

def main():
    """主测试函数"""
    print("退休年龄计算MCP服务 - 功能测试")
    print("=" * 60)
    
    try:
        # 运行各项测试
        test_retirement_calculator()
        test_mcp_service()
        test_pension_calculation()
        
        print("\n" + "=" * 60)
        print("所有测试完成！")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
