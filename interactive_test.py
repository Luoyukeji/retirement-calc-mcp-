#!/usr/bin/env python3
"""
交互式退休年龄计算测试脚本
允许用户直接输入参数进行测试
"""

from retirement_calculator import RetirementCalculator, RetirementMCPService

def interactive_test():
    """交互式测试函数"""
    print("=" * 60)
    print("退休年龄计算器 - 交互式测试")
    print("=" * 60)
    
    calculator = RetirementCalculator()
    service = RetirementMCPService()
    
    while True:
        print("\n请选择测试类型:")
        print("1. 计算退休年龄")
        print("2. 计算完整退休信息")
        print("3. 计算养老金详情")
        print("4. 退出")
        
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == "4":
            print("感谢使用！再见！")
            break
            
        elif choice == "1":
            test_retirement_age(calculator)
        elif choice == "2":
            test_retirement_info(calculator)
        elif choice == "3":
            test_pension_calculation(calculator)
        else:
            print("无效选择，请重新输入！")

def test_retirement_age(calculator):
    """测试退休年龄计算"""
    print("\n--- 退休年龄计算测试 ---")
    
    try:
        gender = input("请输入性别 (male/female): ").strip().lower()
        if gender not in ['male', 'female']:
            print("性别必须是 'male' 或 'female'")
            return
            
        birth_year = int(input("请输入出生年份 (如1990): "))
        if birth_year < 1900 or birth_year > 2024:
            print("出生年份必须在1900-2024之间")
            return
            
        is_cadre_input = input("是否为干部? (y/n): ").strip().lower()
        is_cadre = is_cadre_input in ['y', 'yes', '是']
        
        print(f"\n输入参数:")
        print(f"  性别: {gender}")
        print(f"  出生年份: {birth_year}")
        print(f"  是否为干部: {is_cadre}")
        
        retirement_age = calculator.calculate_retirement_age(gender, birth_year, is_cadre)
        print(f"\n计算结果:")
        print(f"  退休年龄: {retirement_age}岁")
        
    except ValueError:
        print("输入格式错误，请输入有效的数字！")
    except Exception as e:
        print(f"计算错误: {e}")

def test_retirement_info(calculator):
    """测试完整退休信息计算"""
    print("\n--- 完整退休信息计算测试 ---")
    
    try:
        gender = input("请输入性别 (male/female): ").strip().lower()
        if gender not in ['male', 'female']:
            print("性别必须是 'male' 或 'female'")
            return
            
        birth_year = int(input("请输入出生年份 (如1990): "))
        if birth_year < 1900 or birth_year > 2024:
            print("出生年份必须在1900-2024之间")
            return
            
        is_cadre_input = input("是否为干部? (y/n): ").strip().lower()
        is_cadre = is_cadre_input in ['y', 'yes', '是']
        
        print(f"\n输入参数:")
        print(f"  性别: {gender}")
        print(f"  出生年份: {birth_year}")
        print(f"  是否为干部: {is_cadre}")
        
        retirement_info = calculator.calculate_retirement_info(birth_year, gender, is_cadre)
        print(f"\n计算结果:")
        print(f"  当前年龄: {retirement_info.current_age}岁")
        print(f"  退休年龄: {retirement_info.retirement_age}岁")
        print(f"  距离退休: {retirement_info.years_to_retirement}年")
        print(f"  退休年份: {retirement_info.retirement_year}年")
        print(f"  月养老金: {retirement_info.monthly_pension:.2f}元")
        print(f"  总养老金: {retirement_info.total_pension:.2f}元")
        
    except ValueError:
        print("输入格式错误，请输入有效的数字！")
    except Exception as e:
        print(f"计算错误: {e}")

def test_pension_calculation(calculator):
    """测试养老金计算"""
    print("\n--- 养老金计算测试 ---")
    
    try:
        current_age = int(input("请输入当前年龄: "))
        if current_age < 18 or current_age > 100:
            print("年龄必须在18-100之间")
            return
            
        retirement_age = int(input("请输入退休年龄 (如65): "))
        if retirement_age < current_age or retirement_age > 100:
            print("退休年龄必须大于当前年龄且小于100")
            return
            
        print(f"\n输入参数:")
        print(f"  当前年龄: {current_age}岁")
        print(f"  退休年龄: {retirement_age}岁")
        
        monthly_pension = calculator.calculate_monthly_pension(current_age, retirement_age)
        years_contributed = retirement_age - current_age
        
        print(f"\n计算结果:")
        print(f"  缴费年限: {years_contributed}年")
        print(f"  月养老金: {monthly_pension:.2f}元")
        print(f"  年养老金: {monthly_pension * 12:.2f}元")
        
    except ValueError:
        print("输入格式错误，请输入有效的数字！")
    except Exception as e:
        print(f"计算错误: {e}")

if __name__ == "__main__":
    interactive_test()
