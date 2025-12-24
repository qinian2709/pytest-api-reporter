# Pytest API Reporter - 项目总结

## 项目信息

- **项目名称**: Pytest API Reporter
- **项目目录**: pytest-api-reporter
- **项目类型**: 接口自动化测试框架
- **基于**: pytest + HTML报告

## 核心功能

1. 自动收集pytest测试结果
2. 生成美观的HTML测试报告
3. 支持多种接口信息定义方式
4. 提供详细的测试统计和错误信息

## 文件结构

```
pytest-api-reporter/
├── tests/              # 测试文件
├── templates/          # 报告模板
├── reports/           # 报告输出
└── docs/              # 文档
```

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 运行测试
pytest tests/test_example.py -v

# 查看报告
open reports/test_report.html
```

详细文档请查看 `docs/` 目录。
