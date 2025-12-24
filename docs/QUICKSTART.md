# Pytest接口自动化测试报告 - 快速开始

## 📋 文件说明

- `templates/report_template.html` - HTML报告模板
- `tests/conftest.py` - Pytest插件，自动收集测试结果并生成报告
- `tests/test_example.py` - 示例测试用例
- `requirements.txt` - 依赖包列表
- `docs/USAGE_GUIDE.md` - 详细使用指南

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行测试

```bash
pytest tests/test_example.py -v
```

### 3. 查看报告

运行完成后会自动生成：
- `reports/test_report.html` - HTML测试报告（在浏览器中打开）
- `reports/test_report_data.json` - JSON格式的测试数据

```bash
# macOS
open reports/test_report.html

# Linux
xdg-open reports/test_report.html

# Windows
start reports/test_report.html
```

## 📝 编写测试用例

### 方式一：使用pytest marker（推荐）

```python
import pytest

@pytest.mark.api_method("POST")
@pytest.mark.api_path("/api/user/login")
def test_user_login():
    """测试用户登录"""
    # 你的测试代码
    assert True
```

### 方式二：使用函数文档字符串

```python
def test_user_login():
    """
    POST /api/user/login
    测试用户登录接口
    """
    # 你的测试代码
    assert True
```

### 方式三：使用fixture

```python
@pytest.fixture
def api_method():
    return "GET"

@pytest.fixture
def api_path():
    return "/api/user/info"

def test_get_user_info(api_method, api_path):
    # 你的测试代码
    assert True
```

## ✨ 报告功能

- ✅ 统计概览（总数、通过、失败、跳过、错误）
- 📊 可视化饼图
- 📋 详细的测试用例列表
- 🔍 按状态筛选
- 📄 错误详情查看
- 📱 响应式设计，支持移动端

## 📚 更多信息

查看 `docs/USAGE_GUIDE.md` 获取详细的使用说明和配置选项。

