# 项目目录结构说明

## 📁 目录结构

```
pytest-api-reporter/
├── tests/                          # 测试文件目录
│   ├── __init__.py                # Python包初始化文件
│   ├── conftest.py                # Pytest配置和插件（自动收集测试结果）
│   └── test_example.py            # 示例测试用例
│
├── templates/                      # 模板文件目录
│   └── report_template.html        # HTML报告模板
│
├── reports/                        # 测试报告输出目录（自动生成）
│   ├── .gitkeep                   # 保持目录在git中被跟踪
│   ├── test_report.html           # HTML测试报告（运行测试后自动生成）
│   └── test_report_data.json      # JSON格式的测试数据（运行测试后自动生成）
│
├── docs/                          # 文档目录
│   ├── QUICKSTART.md              # 快速开始指南
│   ├── USAGE_GUIDE.md             # 详细使用说明
│   ├── DATA_STRUCTURE.md          # 数据结构说明
│   ├── FRAMEWORK_EXPLANATION.md   # 框架详细说明
│   ├── EXECUTION_FLOW.md          # 执行流程图
│   ├── PROJECT_STRUCTURE.md       # 项目结构说明（本文件）
│   └── CHANGELOG.md               # 更新日志
│
├── .gitignore                     # Git忽略文件配置
├── requirements.txt               # Python依赖包列表
├── README.md                      # 项目主说明文档
└── .project_info                  # 项目信息文件
```

## 📝 目录说明

### tests/
存放所有测试用例文件和pytest配置。

- **conftest.py**: Pytest插件，负责：
  - 注册自定义marker（api_method, api_path）
  - 收集测试执行结果
  - 生成HTML报告和JSON数据
  - 自动处理测试会话的开始和结束

- **test_example.py**: 示例测试用例，演示：
  - 使用marker定义接口信息
  - 使用文档字符串定义接口信息
  - 使用fixture定义接口信息
  - 各种测试状态（通过、失败、跳过）

### templates/
存放报告模板文件。

- **report_template.html**: HTML报告模板，包含：
  - 统计概览卡片
  - 可视化饼图
  - 测试用例详情表格
  - 筛选和错误详情功能

### reports/
测试报告输出目录，运行测试后自动生成。

- **test_report.html**: 最终的HTML测试报告
- **test_report_data.json**: JSON格式的测试数据（可用于其他工具）

### docs/
项目文档目录。

- **QUICKSTART.md**: 快速开始指南
- **USAGE_GUIDE.md**: 详细的使用说明和配置选项
- **DATA_STRUCTURE.md**: 报告数据结构的详细说明
- **FRAMEWORK_EXPLANATION.md**: 框架详细说明和执行顺序
- **EXECUTION_FLOW.md**: 执行流程图和关键概念
- **PROJECT_STRUCTURE.md**: 项目结构说明（本文件）
- **CHANGELOG.md**: 项目更新日志

## 🔄 工作流程

1. **编写测试用例** → 在 `tests/` 目录下创建测试文件
2. **运行测试** → 执行 `pytest tests/`
3. **自动收集结果** → `conftest.py` 插件自动收集测试结果
4. **生成报告** → 自动在 `reports/` 目录生成HTML和JSON报告
5. **查看报告** → 在浏览器中打开 `reports/test_report.html`

## 📦 文件说明

### 核心文件

- **conftest.py**: Pytest插件核心，负责结果收集和报告生成
- **report_template.html**: 报告模板，定义了报告的样式和功能

### 配置文件

- **requirements.txt**: 项目依赖
- **.gitignore**: Git忽略规则
- **.project_info**: 项目基本信息

### 文档文件

- **README.md**: 项目主文档
- **docs/**: 详细文档目录

## 🎯 使用建议

1. **测试文件组织**: 可以按模块创建子目录，如 `tests/api/`, `tests/unit/` 等
2. **报告管理**: 可以配置报告文件名包含时间戳，避免覆盖
3. **模板定制**: 可以修改 `templates/report_template.html` 来自定义报告样式
4. **数据导出**: JSON数据可以用于CI/CD集成或其他分析工具

## 📋 文件命名规范

### 文档文件
- 使用大写字母和下划线：`QUICKSTART.md`, `USAGE_GUIDE.md`
- 清晰描述文件内容

### 代码文件
- 使用小写字母和下划线：`conftest.py`, `test_example.py`
- 遵循Python命名规范

### 模板文件
- 使用小写字母和下划线：`report_template.html`
- 简洁明了
