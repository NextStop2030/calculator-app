# 在线网页计算器

一个基于Python Flask的现代化网页计算器，支持基本数学运算和高级功能。

## 功能特性

- ✅ **基本运算**: 加、减、乘、除
- ✅ **高级运算**: 幂运算、平方根、百分比
- ✅ **括号支持**: 支持复杂表达式计算
- ✅ **历史记录**: 自动保存计算历史
- ✅ **键盘支持**: 支持键盘输入操作
- ✅ **响应式设计**: 适配移动端和桌面端
- ✅ **现代化UI**: 美观的渐变背景和动画效果

## 技术栈

- **后端**: Python Flask
- **前端**: HTML5, CSS3, JavaScript
- **样式**: 现代化CSS设计，支持暗色模式
- **交互**: 异步API调用，实时计算

## 安装和运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python app.py
```

### 3. 访问应用

打开浏览器访问: http://localhost:5000

## 项目结构

```
calculator/
├── app.py              # Flask后端应用
├── requirements.txt    # Python依赖
├── templates/
│   └── index.html      # 前端界面
└── README.md          # 项目说明
```

## 使用说明

### 基本操作

1. **数字输入**: 点击数字按钮或使用键盘输入
2. **运算符**: 点击运算符按钮或使用键盘快捷键
3. **计算**: 点击"="按钮或按Enter键进行计算
4. **清空**: 点击"C"按钮或按Escape键清空
5. **退格**: 点击"⌫"按钮或按Backspace键删除最后一个字符

### 支持的运算符

- `+` - 加法
- `-` - 减法  
- `×` 或 `*` - 乘法
- `÷` 或 `/` - 除法
- `^` - 幂运算
- `√` - 平方根
- `%` - 百分比
- `(` `)` - 括号

### 键盘快捷键

- **数字键 0-9**: 输入数字
- **运算符键**: `+`, `-`, `*`, `/`
- **Enter 或 =**: 计算结果
- **Escape**: 清空所有
- **Backspace**: 删除最后一个字符
- **括号**: `(`, `)`
- **小数点**: `.`
- **百分比**: `%`

## API接口

### 计算接口

```http
POST /calculate
Content-Type: application/json

{
    "expression": "2+3*4"
}
```

响应:
```json
{
    "result": 14,
    "error": null
}
```

### 历史记录接口

```http
GET /history
```

响应:
```json
{
    "history": ["2+3=5", "4*5=20"]
}
```

## 安全特性

- 表达式安全检查，防止代码注入
- 输入验证和错误处理
- 防止除零错误和溢出
- 安全的数学运算处理

## 浏览器兼容性

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## 开发说明

### 添加新功能

1. 在 `app.py` 的 `Calculator` 类中添加新的运算方法
2. 在 `templates/index.html` 中添加对应的UI按钮
3. 更新JavaScript事件处理函数

### 自定义样式

修改 `templates/index.html` 中的CSS样式来自定义外观。

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。