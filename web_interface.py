#!/usr/bin/env python3
"""
退休年龄计算Web界面
提供简单的Web界面来使用退休计算服务
"""

from flask import Flask, render_template_string, request, jsonify
from retirement_calculator import RetirementMCPService
import json

app = Flask(__name__)
service = RetirementMCPService()

# HTML模板
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>退休年龄计算器</title>
    <style>
        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            margin-bottom: 30px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #34495e;
        }
        select, input {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
        }
        button {
            background-color: #3498db;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            width: 100%;
        }
        button:hover {
            background-color: #2980b9;
        }
        .result {
            margin-top: 30px;
            padding: 20px;
            background-color: #ecf0f1;
            border-radius: 5px;
            display: none;
        }
        .result h3 {
            color: #27ae60;
            margin-top: 0;
        }
        .result-item {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
            padding: 8px 0;
            border-bottom: 1px solid #ddd;
        }
        .result-label {
            font-weight: bold;
            color: #2c3e50;
        }
        .result-value {
            color: #e74c3c;
            font-weight: bold;
        }
        .error {
            color: #e74c3c;
            background-color: #fdf2f2;
            padding: 10px;
            border-radius: 5px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏖️ 退休年龄计算器</h1>
        
        <form id="retirementForm">
            <div class="form-group">
                <label for="gender">性别:</label>
                <select id="gender" name="gender" required>
                    <option value="">请选择性别</option>
                    <option value="male">男性</option>
                    <option value="female">女性</option>
                </select>
            </div>
            
            <div class="form-group">
                <label for="birth_year">出生年份:</label>
                <input type="number" id="birth_year" name="birth_year" 
                       min="1950" max="2020" value="1990" required>
            </div>
            
            <div class="form-group" id="cadreGroup" style="display: none;">
                <label for="is_cadre">职业类型:</label>
                <select id="is_cadre" name="is_cadre">
                    <option value="false">工人</option>
                    <option value="true">干部</option>
                </select>
            </div>
            
            <button type="submit">计算退休信息</button>
        </form>
        
        <div id="result" class="result">
            <h3>📊 计算结果</h3>
            <div id="resultContent"></div>
        </div>
        
        <div id="error" class="error" style="display: none;"></div>
    </div>

    <script>
        // 显示/隐藏干部选项
        document.getElementById('gender').addEventListener('change', function() {
            const cadreGroup = document.getElementById('cadreGroup');
            if (this.value === 'female') {
                cadreGroup.style.display = 'block';
            } else {
                cadreGroup.style.display = 'none';
            }
        });
        
        // 表单提交
        document.getElementById('retirementForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = {
                gender: formData.get('gender'),
                birth_year: parseInt(formData.get('birth_year')),
                is_cadre: formData.get('is_cadre') === 'true'
            };
            
            try {
                const response = await fetch('/calculate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                if (result.success) {
                    displayResult(result.data);
                    hideError();
                } else {
                    showError(result.error);
                    hideResult();
                }
            } catch (error) {
                showError('计算过程中出现错误，请重试');
                hideResult();
            }
        });
        
        function displayResult(data) {
            const resultDiv = document.getElementById('result');
            const contentDiv = document.getElementById('resultContent');
            
            contentDiv.innerHTML = `
                <div class="result-item">
                    <span class="result-label">当前年龄:</span>
                    <span class="result-value">${data.current_age}岁</span>
                </div>
                <div class="result-item">
                    <span class="result-label">退休年龄:</span>
                    <span class="result-value">${data.retirement_age}岁</span>
                </div>
                <div class="result-item">
                    <span class="result-label">距离退休:</span>
                    <span class="result-value">${data.years_to_retirement}年</span>
                </div>
                <div class="result-item">
                    <span class="result-label">退休年份:</span>
                    <span class="result-value">${data.retirement_year}年</span>
                </div>
                <div class="result-item">
                    <span class="result-label">月养老金:</span>
                    <span class="result-value">¥${data.monthly_pension.toFixed(2)}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">总养老金:</span>
                    <span class="result-value">¥${data.total_pension.toFixed(2)}</span>
                </div>
            `;
            
            resultDiv.style.display = 'block';
        }
        
        function showError(message) {
            const errorDiv = document.getElementById('error');
            errorDiv.textContent = message;
            errorDiv.style.display = 'block';
        }
        
        function hideError() {
            document.getElementById('error').style.display = 'none';
        }
        
        function hideResult() {
            document.getElementById('result').style.display = 'none';
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """主页"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/calculate', methods=['POST'])
def calculate():
    """计算退休信息"""
    try:
        data = request.get_json()
        
        # 验证数据
        if not data or 'gender' not in data or 'birth_year' not in data:
            return jsonify({'success': False, 'error': '缺少必要参数'})
        
        # 调用服务计算
        result = service.get_retirement_info(data)
        
        if result['success']:
            return jsonify(result)
        else:
            return jsonify({'success': False, 'error': result['error']})
            
    except Exception as e:
        return jsonify({'success': False, 'error': f'服务器错误: {str(e)}'})

@app.route('/api/retirement_age', methods=['POST'])
def api_retirement_age():
    """API接口：计算退休年龄"""
    try:
        data = request.get_json()
        result = service.get_retirement_age(data)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/retirement_info', methods=['POST'])
def api_retirement_info():
    """API接口：计算退休信息"""
    try:
        data = request.get_json()
        result = service.get_retirement_info(data)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print("启动退休年龄计算Web服务...")
    print("访问地址: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
