# 退休年龄计算MCP服务

这是一个基于MCP（Model Context Protocol）的退休年龄计算服务，提供退休年龄计算、养老金估算等功能。支持多种使用方式，包括命令行、Web界面、交互式测试和MCP协议集成。

## 🚀 功能特性

- **退休年龄计算**: 根据性别、出生年份和职业类型计算退休年龄
- **退休信息分析**: 提供完整的退休规划信息
- **养老金估算**: 计算预期养老金金额
- **退休规划建议**: 提供个性化的退休储蓄建议
- **多种接口**: 支持命令行、Web界面、交互式测试和MCP协议
- **错误处理**: 完善的输入验证和错误提示机制

## 📁 文件结构

```
retirement-calc-mcp-/
├── retirement_calculator.py    # 核心计算逻辑
├── mcp_server.py              # MCP服务器实现
├── mcp_retirement_calculator.json  # MCP配置文件
├── web_interface.py           # Web界面实现
├── test_retirement.py         # 自动化测试脚本
├── interactive_test.py        # 交互式测试脚本
├── test_mcp_client.py         # MCP服务测试客户端
├── start_services.bat         # Windows启动脚本
├── start_services.ps1         # PowerShell启动脚本
└── README.md                  # 项目说明
```

## 🛠️ 安装和运行

### 1. 环境要求

- Python 3.7+
- 无需额外依赖包（核心功能使用标准库）

### 2. 快速开始

#### 方式1：使用启动脚本（推荐）
```bash
# Windows
start_services.bat

# PowerShell
.\start_services.ps1
```

#### 方式2：直接运行
```bash
# 功能测试
python test_retirement.py

# 交互式测试
python interactive_test.py

# Web界面
python web_interface.py

# MCP服务器
python mcp_server.py
```

## 🎯 使用方式

### 1. 交互式测试（推荐新手）

```bash
python interactive_test.py
```

支持自定义参数输入，实时计算：
- 退休年龄计算
- 完整退休信息
- 养老金详情

### 2. 自动化测试

```bash
python test_retirement.py
```

运行预设测试用例，验证所有功能。

### 3. Web界面

```bash
python web_interface.py
```

访问 http://localhost:5000 使用图形化界面。

### 4. MCP协议集成

#### 配置MCP服务

在支持MCP的AI系统中（如Cursor、Claude）添加配置：

```json
{
  "mcpServers": {
    "retirement-calculator": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/retirement-calc-mcp-",
      "env": {
        "PYTHONPATH": "/path/to/retirement-calc-mcp-"
      }
    }
  }
}
```

#### 使用示例

配置完成后，可以直接询问AI助手：
- "计算男性1990年出生的退休年龄"
- "估算女性1985年干部的养老金"
- "提供退休规划建议"

## 📊 退休年龄政策

根据中国最新退休政策（2025年实施）：

- **男性**: 65岁
- **女性干部**: 65岁  
- **女性工人**: 60岁

## 💰 养老金计算

养老金计算基于以下因素：

- **基础养老金**: 基于缴费年限和平均工资
- **个人账户养老金**: 基于个人缴费积累
- **预期寿命**: 78岁（可根据实际情况调整）

## 🔧 开发和使用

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

## 🎥 演示和测试

### 录制视频建议

1. **项目介绍**（1分钟）
   - 展示项目结构和功能
   - 说明MCP服务的作用

2. **功能演示**（3-4分钟）
   - 运行交互式测试
   - 展示Web界面
   - 演示MCP集成

3. **实际应用**（2-3分钟）
   - 输入自定义参数
   - 展示计算结果
   - 解释政策规则

### 测试命令序列

```bash
# 1. 展示项目结构
dir

# 2. 运行交互式测试
python interactive_test.py

# 3. 启动Web界面
python web_interface.py

# 4. 展示MCP服务器
python mcp_server.py
```

## ⚠️ 注意事项

- 计算结果仅供参考，实际退休政策可能有所变化
- 养老金计算基于简化模型，实际金额可能有所不同
- 建议结合专业财务顾问的建议进行退休规划
- MCP服务器需要按照JSON-RPC协议格式接收请求

## 🔄 扩展功能

可以通过修改 `RetirementCalculator` 类来：

- 调整养老金计算参数
- 添加更多退休政策支持
- 集成其他金融计算功能
- 支持多国家/地区政策
- 添加图形化图表展示

## 📝 更新日志

- **v1.0.0**: 基础退休年龄计算功能
- **v1.1.0**: 添加养老金计算和MCP服务
- **v1.2.0**: 新增Web界面和交互式测试
- **v1.3.0**: 完善错误处理和用户指南

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交Issue和Pull Request来改进项目！

---

**快速开始**: 运行 `python interactive_test.py` 开始体验！
