"""
在线网页计算器 - Flask后端应用
支持基本数学运算：加、减、乘、除、幂运算、平方根等
"""

from flask import Flask, render_template, request, jsonify
import math
import re

app = Flask(__name__)

class Calculator:
    """计算器核心类，处理数学运算"""
    
    @staticmethod
    def evaluate_expression(expression: str) -> dict:
        """
        计算数学表达式
        
        Args:
            expression: 数学表达式字符串
            
        Returns:
            dict: 包含结果和错误信息的字典
        """
        try:
            # 清理表达式，移除空格
            expression = expression.strip()
            
            # 安全检查：防止执行任意代码
            if not Calculator._is_safe_expression(expression):
                return {"result": None, "error": "表达式包含不安全字符"}
            
            # 替换常见数学符号
            expression = expression.replace('×', '*')
            expression = expression.replace('÷', '/')
            expression = expression.replace('^', '**')
            
            # 处理百分比
            expression = Calculator._process_percentage(expression)
            
            # 处理平方根
            expression = Calculator._process_sqrt(expression)
            
            # 计算表达式
            result = eval(expression)
            
            # 处理特殊结果
            if result == float('inf') or result == float('-inf'):
                return {"result": None, "error": "计算结果超出范围"}
            
            # 格式化结果
            formatted_result = Calculator._format_result(result)
            
            return {"result": formatted_result, "error": None}
            
        except ZeroDivisionError:
            return {"result": None, "error": "除数不能为零"}
        except SyntaxError:
            return {"result": None, "error": "表达式语法错误"}
        except Exception as e:
            return {"result": None, "error": f"计算错误: {str(e)}"}
    
    @staticmethod
    def _is_safe_expression(expression: str) -> bool:
        """检查表达式是否安全"""
        # 只允许数字、基本运算符、括号、小数点、空格，以及乘除符号
        safe_pattern = r'^[0-9+\-*/().\s%√^×÷]+$'
        return bool(re.match(safe_pattern, expression))
    
    @staticmethod
    def _process_percentage(expression: str) -> str:
        """处理百分比运算"""
        # 将 x% 转换为 x/100
        pattern = r'(\d+(?:\.\d+)?)%'
        def replace_percentage(match):
            number = float(match.group(1))
            return f'({number}/100)'
        
        return re.sub(pattern, replace_percentage, expression)
    
    @staticmethod
    def _process_sqrt(expression: str) -> str:
        """处理平方根运算"""
        # 将 √x 转换为 math.sqrt(x)
        pattern = r'√(\d+(?:\.\d+)?)'
        def replace_sqrt(match):
            number = float(match.group(1))
            return f'math.sqrt({number})'
        
        return re.sub(pattern, replace_sqrt, expression)
    
    @staticmethod
    def _format_result(result):
        """格式化结果"""
        if isinstance(result, float):
            # 如果是整数，显示为整数格式
            if result.is_integer():
                return int(result)
            # 保留最多10位小数
            return round(result, 10)
        return result

# API路由
@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    """计算API接口"""
    data = request.get_json()
    
    if not data or 'expression' not in data:
        return jsonify({"result": None, "error": "缺少表达式参数"})
    
    expression = data['expression']
    
    # 处理特殊功能
    if expression.lower() == 'clear':
        return jsonify({"result": "", "error": None})
    
    # 计算表达式
    result = Calculator.evaluate_expression(expression)
    
    return jsonify(result)

@app.route('/history', methods=['GET'])
def get_history():
    """获取计算历史（简化版）"""
    # 在实际应用中，这里应该从数据库获取历史记录
    return jsonify({"history": []})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)