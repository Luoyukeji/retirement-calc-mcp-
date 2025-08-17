#!/usr/bin/env python3
"""
退休年龄计算MCP服务
提供退休年龄计算、养老金估算等功能
"""

import json
import logging
from datetime import datetime, date
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class RetirementInfo:
    """退休信息数据类"""
    current_age: int
    retirement_age: int
    years_to_retirement: int
    retirement_year: int
    life_expectancy: int
    retirement_years: int
    monthly_pension: float
    total_pension: float
    recommended_savings: float

@dataclass
class PensionCalculation:
    """养老金计算数据类"""
    basic_pension: float
    personal_account: float
    total_monthly: float
    total_yearly: float
    replacement_rate: float

class RetirementCalculator:
    """退休年龄计算器"""
    
    def __init__(self):
        # 中国退休年龄政策（2025年实施）
        self.retirement_ages = {
            'male': 65,
            'female_cadre': 65,
            'female_worker': 60
        }
        
        # 养老金计算参数
        self.pension_params = {
            'basic_pension_rate': 0.02,  # 基础养老金计发比例
            'personal_account_rate': 0.008,  # 个人账户养老金计发比例
            'average_salary': 8000,  # 平均工资（元/月）
            'contribution_years': 35,  # 缴费年限
            'life_expectancy': 78  # 预期寿命
        }
    
    def calculate_retirement_age(self, gender: str, birth_year: int, 
                               is_cadre: bool = False) -> int:
        """
        计算退休年龄
        
        Args:
            gender: 性别 ('male' 或 'female')
            birth_year: 出生年份
            is_cadre: 是否为干部（仅女性适用）
        
        Returns:
            退休年龄
        """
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
        """
        计算完整的退休信息
        
        Args:
            birth_year: 出生年份
            gender: 性别
            is_cadre: 是否为干部
        
        Returns:
            退休信息对象
        """
        current_year = datetime.now().year
        current_age = current_year - birth_year
        retirement_age = self.calculate_retirement_age(gender, birth_year, is_cadre)
        years_to_retirement = retirement_age - current_age
        retirement_year = current_year + years_to_retirement
        
        # 计算养老金
        monthly_pension = self.calculate_monthly_pension(current_age, retirement_age)
        total_pension = monthly_pension * 12 * self.pension_params['life_expectancy']
        
        # 建议储蓄金额（假设需要覆盖退休后20年的生活费用）
        recommended_savings = monthly_pension * 12 * 20
        
        return RetirementInfo(
            current_age=current_age,
            retirement_age=retirement_age,
            years_to_retirement=max(0, years_to_retirement),
            retirement_year=retirement_year,
            life_expectancy=self.pension_params['life_expectancy'],
            retirement_years=self.pension_params['life_expectancy'] - retirement_age,
            monthly_pension=monthly_pension,
            total_pension=total_pension,
            recommended_savings=recommended_savings
        )
    
    def calculate_monthly_pension(self, current_age: int, retirement_age: int) -> float:
        """
        计算月养老金
        
        Args:
            current_age: 当前年龄
            retirement_age: 退休年龄
        
        Returns:
            月养老金金额
        """
        # 基础养老金
        contribution_years = retirement_age - 25  # 假设25岁开始工作
        basic_pension = (self.pension_params['average_salary'] * 
                        self.pension_params['basic_pension_rate'] * 
                        contribution_years)
        
        # 个人账户养老金
        personal_account = (self.pension_params['average_salary'] * 0.08 * 
                          contribution_years * 
                          self.pension_params['personal_account_rate'])
        
        return basic_pension + personal_account
    
    def calculate_pension_details(self, birth_year: int, gender: str, 
                                is_cadre: bool = False) -> PensionCalculation:
        """
        计算详细的养老金信息
        
        Args:
            birth_year: 出生年份
            gender: 性别
            is_cadre: 是否为干部
        
        Returns:
            养老金计算详情
        """
        retirement_age = self.calculate_retirement_age(gender, birth_year, is_cadre)
        contribution_years = retirement_age - 25
        
        # 基础养老金
        basic_pension = (self.pension_params['average_salary'] * 
                        self.pension_params['basic_pension_rate'] * 
                        contribution_years)
        
        # 个人账户养老金
        personal_account = (self.pension_params['average_salary'] * 0.08 * 
                          contribution_years * 
                          self.pension_params['personal_account_rate'])
        
        total_monthly = basic_pension + personal_account
        total_yearly = total_monthly * 12
        
        # 替代率（养老金占退休前工资的比例）
        replacement_rate = (total_monthly / self.pension_params['average_salary']) * 100
        
        return PensionCalculation(
            basic_pension=basic_pension,
            personal_account=personal_account,
            total_monthly=total_monthly,
            total_yearly=total_yearly,
            replacement_rate=replacement_rate
        )

class RetirementMCPService:
    """退休年龄计算MCP服务"""
    
    def __init__(self):
        self.calculator = RetirementCalculator()
    
    def get_retirement_age(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取退休年龄
        
        Args:
            params: 包含性别、出生年份等参数
        
        Returns:
            退休年龄信息
        """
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
            logger.error(f"计算退休年龄时出错: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_retirement_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取完整的退休信息
        
        Args:
            params: 包含性别、出生年份等参数
        
        Returns:
            完整的退休信息
        """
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
            logger.error(f"计算退休信息时出错: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_pension_details(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取养老金计算详情
        
        Args:
            params: 包含性别、出生年份等参数
        
        Returns:
            养老金计算详情
        """
        try:
            gender = params.get('gender', 'male')
            birth_year = params.get('birth_year', 1990)
            is_cadre = params.get('is_cadre', False)
            
            pension_details = self.calculator.calculate_pension_details(
                birth_year, gender, is_cadre
            )
            
            return {
                'success': True,
                'data': asdict(pension_details)
            }
        except Exception as e:
            logger.error(f"计算养老金详情时出错: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_retirement_planning_advice(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        获取退休规划建议
        
        Args:
            params: 包含年龄、收入、储蓄等参数
        
        Returns:
            退休规划建议
        """
        try:
            current_age = params.get('current_age', 30)
            monthly_income = params.get('monthly_income', 8000)
            current_savings = params.get('current_savings', 100000)
            target_retirement_age = params.get('target_retirement_age', 65)
            
            years_to_retirement = target_retirement_age - current_age
            monthly_savings_needed = (current_savings * 0.04) / 12  # 4%法则
            
            advice = {
                'current_age': current_age,
                'target_retirement_age': target_retirement_age,
                'years_to_retirement': years_to_retirement,
                'recommended_monthly_savings': monthly_savings_needed,
                'savings_rate': (monthly_savings_needed / monthly_income) * 100,
                'tips': [
                    "建议将收入的10-15%用于退休储蓄",
                    "考虑投资组合多样化，包括股票、债券等",
                    "定期评估和调整退休计划",
                    "考虑通货膨胀对购买力的影响"
                ]
            }
            
            return {
                'success': True,
                'data': advice
            }
        except Exception as e:
            logger.error(f"生成退休规划建议时出错: {e}")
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
    
    # 测试养老金详情
    result = retirement_service.get_pension_details(test_params)
    print(f"养老金详情: {result}")

if __name__ == "__main__":
    main()
