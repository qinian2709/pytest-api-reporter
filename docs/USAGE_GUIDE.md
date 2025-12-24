# Pytest接口自动化测试报告使用指南

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 基本使用

直接运行pytest，插件会自动收集测试结果并生成HTML报告：

```bash
pytest tests/test_example.py -v
```

运行完成后，会在当前目录生成：
- `test_report.html` - HTML测试报告
- `test_report_data.json` - JSON格式的测试数据

### 2. 指定接口信息的方式

#### 方式一：使用pytest marker（推荐）

```python
import pytest

@pytest.mark.api_method("POST")
@pytest.mark.api_path("/api/user/login")
def test_user_login():
    """测试用户登录"""
    # 测试代码
    assert True
```

#### 方式二：使用函数文档字符串

```python
def test_user_login():
    """
    POST /api/user/login
    测试用户登录接口
    """
    # 测试代码
    assert True
```

#### 方式三：使用fixture

```python
@pytest.fixture
def api_method():
    return "GET"

@pytest.fixture
def api_path():
    return "/api/user/info"

def test_get_user_info(api_method, api_path):
    # 测试代码
    assert True
```

### 3. 运行所有测试

```bash
# 运行所有测试文件
pytest

# 运行指定目录
pytest tests/

# 运行指定文件
pytest test_api_example.py

# 显示详细输出
pytest -v

# 显示更详细的输出
pytest -vv
```

### 4. 查看报告

运行测试后，在浏览器中打开生成的 `test_report.html` 文件：

```bash
# macOS
open test_report.html

# Linux
xdg-open test_report.html

# Windows
start test_report.html
```

## 报告功能

生成的HTML报告包含以下功能：

1. **统计概览**
   - 总用例数
   - 通过/失败/跳过/错误数量及百分比
   - 总耗时

2. **可视化图表**
   - 饼图展示测试结果分布

3. **测试用例详情**
   - 显示每个用例的状态、HTTP方法、接口路径、耗时等信息
   - 支持按状态筛选（全部/通过/失败/跳过/错误）
   - 可展开查看失败用例的错误详情

## 自定义配置

### 修改报告输出路径

编辑 `conftest.py` 中的 `generate_html_report` 函数，修改报告保存路径：

```python
report_path = Path("reports/test_report.html")  # 自定义路径
```

### 添加更多测试信息

可以在 `conftest.py` 的 `pytest_runtest_makereport` 钩子中添加更多信息收集逻辑。

## 示例测试用例

参考 `tests/test_example.py` 文件，其中包含了多种定义接口信息的方式。

## 注意事项

1. 确保 `templates/report_template.html` 模板文件存在
2. 如果测试用例没有指定接口信息，会使用默认值（GET /）
3. 报告会在测试会话结束时自动生成
4. 每次运行测试都会覆盖之前的报告文件

## 故障排除

### 问题：报告没有生成

- 检查是否安装了pytest：`pytest --version`
- 检查 `conftest.py` 是否在测试目录中
- 检查模板文件 `templates/report_template.html` 是否存在

### 问题：接口信息显示不正确

- 确保使用了正确的marker名称：`@pytest.mark.api_method()` 和 `@pytest.mark.api_path()`
- 或者使用函数文档字符串格式：`"""METHOD /path/to/api"""`

### 问题：报告样式显示异常

- 确保HTML文件使用UTF-8编码
- 检查浏览器控制台是否有JavaScript错误

