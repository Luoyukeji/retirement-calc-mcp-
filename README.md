# 退休年龄计算MCP服务

这是一个基于MCP（Model Context Protocol）的退休年龄计算服务，提供退休年龄计算、养老金估算等功能。

## 功能特性

- **退休年龄计算**: 根据性别、出生年份和职业类型计算退休年龄
- **退休信息分析**: 提供完整的退休规划信息
- **养老金估算**: 计算预期养老金金额
- **退休规划建议**: 提供个性化的退休储蓄建议

## 文件结构

```
web-vue/
├── retirement_calculator.py    # 核心计算逻辑
├── mcp_server.py              # MCP服务器实现
├── mcp_retirement_calculator.json  # MCP配置文件
└── README.md                  # 项目说明
```

## 安装和运行

### 1. 安装依赖

确保您的系统已安装Python 3.7+

### 2. 测试服务

```bash
python retirement_calculator.py
```

### 3. 运行MCP服务器

```bash
python mcp_server.py
```

## 使用方法

### 基本计算示例

```python
from retirement_calculator import RetirementMCPService

service = RetirementMCPService()

# 计算退休年龄
params = {
    'gender': 'male',
    'birth_year': 1990,
    'is_cadre': False
}

result = service.get_retirement_age(params)
print(result)

# 获取完整退休信息
retirement_info = service.get_retirement_info(params)
print(retirement_info)
```

### MCP工具

服务提供以下MCP工具：

1. **calculate_retirement_age**: 计算退休年龄
   - 参数: gender, birth_year, is_cadre
   
2. **calculate_retirement_info**: 计算完整退休信息
   - 参数: gender, birth_year, is_cadre
   
3. **calculate_pension**: 计算养老金详情
   - 参数: gender, birth_year, is_cadre, monthly_salary

## 退休年龄政策

根据中国最新退休政策（2025年实施）：

- **男性**: 65岁
- **女性干部**: 65岁  
- **女性工人**: 60岁

## 养老金计算

养老金计算基于以下因素：

- 基础养老金: 基于缴费年限和平均工资
- 个人账户养老金: 基于个人缴费积累
- 预期寿命: 78岁（可根据实际情况调整）

## 配置说明

在 `mcp_retirement_calculator.json` 中配置MCP服务器：

```json
{
  "mcpServers": {
    "retirement-calculator": {
      "command": "python",
      "args": ["mcp_server.py"],
      "env": {
        "PYTHONPATH": "."
      }
    }
  }
}
```

## 扩展功能

可以通过修改 `RetirementCalculator` 类来：

- 调整养老金计算参数
- 添加更多退休政策支持
- 集成其他金融计算功能
- 支持多国家/地区政策

## 注意事项

- 计算结果仅供参考，实际退休政策可能有所变化
- 养老金计算基于简化模型，实际金额可能有所不同
- 建议结合专业财务顾问的建议进行退休规划

## 许可证

本项目仅供学习和研究使用。
