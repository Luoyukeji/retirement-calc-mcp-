#!/usr/bin/env python3
"""
退休年龄计算器
提供退休年龄计算、养老金估算等功能
"""

import json
from datetime import datetime
from typing import Dict, Any
from dataclasses import dataclass, asdict

@dataclass
class RetirementInfo:
    """退休信息数据类"""
    current_age: int
    retirement_age: int
    years_to_retirement: int
    retirement_year: int
    monthly_pension: float
    total_pension: float

class RetirementCalculator:
    """退休年龄计算器"""
    
    def __init__(self):
        # 中国退休年龄政策
        self.retirement_ages = {
            'male': 65,
            'female_cadre': 65,
            'female_worker': 60
        }
        
        # 养老金计算参数
        self.pension_params = {
            'basic_pension_rate': 0.02,
            'personal_account_rate': 0.008,
            'average_salary': 8000,
            'life_expectancy': 78
        }
    
    def calculate_retirement_age(self, gender: str, birth_year: int, 
                               is_cadre: bool = False) -> int:
        """计算退休年龄"""
        if gender == 'male':
            return self.retirement_ages['male']
        elif gender == 'female':
            if is_cadre:
                return self.retirement_ages['female_cadre']
            else:
                return self.retirement_ages['female_worker']
        else:
            raise ValueError("性别必须是 'male' 或 'female'")
    
    def calculate_retirement_info(self, birth_year: int, gender: str, 
                                is_cadre: bool = False) -> RetirementInfo:
        """计算完整的退休信息"""
        current_year = datetime.now().year
        current_age = current_year - birth_year
        retirement_age = self.calculate_retirement_age(gender, birth_year, is_cadre)
        years_to_retirement = max(0, retirement_age - current_age)
        retirement_year = current_year + years_to_retirement
        
        # 计算养老金
        monthly_pension = self.calculate_monthly_pension(current_age, retirement_age)
        total_pension = monthly_pension * 12 * self.pension_params['life_expectancy']
        
        return RetirementInfo(
            current_age=current_age,
            retirement_age=retirement_age,
            years_to_retirement=years_to_retirement,
            retirement_year=retirement_year,
            monthly_pension=monthly_pension,
            total_pension=total_pension
        )
    
    def calculate_monthly_pension(self, current_age: int, retirement_age: int) -> float:
        """计算月养老金"""
        contribution_years = retirement_age - 25
        basic_pension = (self.pension_params['average_salary'] * 
                        self.pension_params['basic_pension_rate'] * 
                        contribution_years)
        
        personal_account = (self.pension_params['average_salary'] * 0.08 * 
                          contribution_years * 
                          self.pension_params['personal_account_rate'])
        
        return basic_pension + personal_account

class RetirementMCPService:
    """退休年龄计算MCP服务"""
    
    def __init__(self):
        self.calculator = RetirementCalculator()
    
    def get_retirement_age(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """获取退休年龄"""
        try:
            gender = params.get('gender', 'male')
            birth_year = params.get('birth_year', 1990)
            is_cadre = params.get('is_cadre', False)
            
            retirement_age = self.calculator.calculate_retirement_age(
                gender, birth_year, is_cadre
            )
            
            return {
                'success': True,
                'retirement_age': retirement_age,
                'gender': gender,
                'birth_year': birth_year,
                'is_cadre': is_cadre
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_retirement_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """获取完整的退休信息"""
        try:
            gender = params.get('gender', 'male')
            birth_year = params.get('birth_year', 1990)
            is_cadre = params.get('is_cadre', False)
            
            retirement_info = self.calculator.calculate_retirement_info(
                birth_year, gender, is_cadre
            )
            
            return {
                'success': True,
                'data': asdict(retirement_info)
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

# 创建服务实例
retirement_service = RetirementMCPService()

def main():
    """主函数 - 用于测试服务"""
    print("退休年龄计算MCP服务")
    print("=" * 50)
    
    # 测试示例
    test_params = {
        'gender': 'male',
        'birth_year': 1990,
        'is_cadre': False
    }
    
    # 测试退休年龄计算
    result = retirement_service.get_retirement_age(test_params)
    print(f"退休年龄: {result}")
    
    # 测试退休信息计算
    result = retirement_service.get_retirement_info(test_params)
    print(f"退休信息: {result}")

if __name__ == "__main__":
    main()
