# 更新日志

## 项目重命名和文件规范化

### 项目重命名
- 项目目录从 `data` 重命名为 `pytest-api-reporter`
- 项目名称更新为 **Pytest API Reporter**

### 文件重命名

#### 文档文件
- `docs/README_pytest_report.md` → `docs/QUICKSTART.md`
- `docs/pytest_usage_guide.md` → `docs/USAGE_GUIDE.md`
- `docs/api_test_report_data_structure.md` → `docs/DATA_STRUCTURE.md`
- `docs/pytest_framework_explanation.md` → `docs/FRAMEWORK_EXPLANATION.md`
- `docs/pytest_execution_flow.md` → `docs/EXECUTION_FLOW.md`
- `PROJECT_STRUCTURE.md` → `docs/PROJECT_STRUCTURE.md`

#### 模板和测试文件
- `templates/api_test_report_template.html` → `templates/report_template.html`
- `tests/test_api_example.py` → `tests/test_example.py`

### 目录结构

```
pytest-api-reporter/
├── tests/                    # 测试文件目录
│   ├── __init__.py
│   ├── conftest.py          # Pytest插件
│   └── test_example.py      # 示例测试用例
├── templates/               # 模板文件目录
│   └── report_template.html # HTML报告模板
├── reports/                 # 报告输出目录
│   ├── .gitkeep
│   ├── test_report.html     # HTML报告（自动生成）
│   └── test_report_data.json # JSON数据（自动生成）
├── docs/                    # 文档目录
│   ├── QUICKSTART.md        # 快速开始
│   ├── USAGE_GUIDE.md       # 使用指南
│   ├── DATA_STRUCTURE.md    # 数据结构
│   ├── FRAMEWORK_EXPLANATION.md # 框架说明
│   ├── EXECUTION_FLOW.md    # 执行流程
│   ├── PROJECT_STRUCTURE.md # 项目结构
│   └── CHANGELOG.md         # 更新日志（本文件）
├── .gitignore              # Git配置
├── requirements.txt        # 依赖包
└── README.md               # 项目说明
```

### 更新内容

1. ✅ 所有文件引用已更新
2. ✅ 所有文档中的路径已更新
3. ✅ 项目名称已统一更新
4. ✅ 文件命名规范统一（使用大写字母和下划线）

