# Pytest API Reporter

基于 pytest 的接口自动化测试框架，支持自动生成美观的 HTML 测试报告。

## 项目简介

Pytest API Reporter 是一个专业的接口自动化测试框架，通过自定义 pytest 插件自动收集测试结果，生成包含统计图表、详细用例列表和错误信息的 HTML 测试报告。

## 📁 项目结构

```
.
├── tests/                          # 测试文件目录
│   ├── __init__.py
│   ├── conftest.py                # Pytest配置和插件
│   └── test_example.py            # 示例测试用例
├── templates/                      # 模板文件目录
│   └── report_template.html        # HTML报告模板
├── reports/                        # 测试报告输出目录（自动生成）
│   ├── test_report.html           # HTML报告（自动生成）
│   └── test_report_data.json      # JSON数据（自动生成）
├── docs/                          # 文档目录
│   ├── QUICKSTART.md              # 快速开始指南
│   ├── USAGE_GUIDE.md             # 详细使用说明
│   ├── DATA_STRUCTURE.md          # 数据结构说明
│   ├── FRAMEWORK_EXPLANATION.md   # 框架详细说明
│   ├── EXECUTION_FLOW.md          # 执行流程图
│   └── PROJECT_STRUCTURE.md       # 项目结构说明
├── requirements.txt               # 依赖包
└── README.md                      # 项目说明（本文件）
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行测试

```bash
# 运行所有测试
pytest

# 运行指定测试文件
pytest tests/test_example.py

# 显示详细输出
pytest -v
```

### 3. 查看报告

测试运行完成后，报告会自动生成在 `reports/` 目录下：

```bash
# macOS
open reports/test_report.html

# Linux
xdg-open reports/test_report.html

# Windows
start reports/test_report.html
```

## 📝 编写测试用例

### 方式一：使用 pytest marker（推荐）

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

### 方式三：使用 fixture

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

- ✅ **统计概览** - 总数、通过、失败、跳过、错误数量及百分比
- 📊 **可视化图表** - 饼图展示测试结果分布
- 📋 **详细列表** - 显示每个用例的状态、HTTP方法、接口路径、耗时等信息
- 🔍 **状态筛选** - 支持按状态筛选（全部/通过/失败/跳过/错误）
- 📄 **错误详情** - 可展开查看失败用例的错误信息
- 📱 **响应式设计** - 支持移动端查看

## 📚 文档

- [快速开始指南](docs/QUICKSTART.md)
- [详细使用说明](docs/USAGE_GUIDE.md)
- [数据结构说明](docs/DATA_STRUCTURE.md)
- [框架详细说明](docs/FRAMEWORK_EXPLANATION.md)
- [执行流程图](docs/EXECUTION_FLOW.md)
- [项目结构说明](docs/PROJECT_STRUCTURE.md)

## 🔧 配置

### 修改报告输出路径

编辑 `tests/conftest.py` 中的 `generate_html_report` 函数。

### 自定义 marker

在 `tests/conftest.py` 的 `pytest_configure` 函数中注册自定义 marker。

## 📦 依赖

- pytest >= 7.0.0
- requests >= 2.28.0

## 📄 许可证

MIT License

