# 接口自动化测试报告数据渲染类型说明

## 数据结构

报告模板需要接收一个 JavaScript 对象，包含以下结构：

### 完整数据结构

```javascript
{
  // 报告元信息
  "meta": {
    "executionTime": "2024-01-15 14:30:00",  // 测试执行时间（字符串，格式：YYYY-MM-DD HH:mm:ss）
    "reportTime": "2024-01-15 14:35:00",     // 报告生成时间（字符串，格式：YYYY-MM-DD HH:mm:ss）
    "totalDuration": 125.5                    // 总耗时（数字，单位：秒）
  },
  
  // 统计信息
  "summary": {
    "total": 50,      // 总用例数（整数）
    "passed": 42,     // 通过用例数（整数）
    "failed": 5,      // 失败用例数（整数）
    "skipped": 2,     // 跳过用例数（整数）
    "error": 1        // 错误用例数（整数）
  },
  
  // 测试用例列表
  "testCases": [
    {
      "id": 1,                              // 用例ID（整数，唯一标识）
      "name": "用户登录接口测试",            // 用例名称（字符串）
      "method": "POST",                     // HTTP方法（字符串：GET/POST/PUT/DELETE/PATCH）
      "path": "/api/user/login",            // 接口路径（字符串）
      "status": "passed",                   // 执行状态（字符串：passed/failed/skipped/error）
      "duration": 0.523,                    // 执行耗时（数字，单位：秒）
      "error": null                         // 错误信息（字符串或null，失败/错误时提供）
    },
    {
      "id": 2,
      "name": "获取用户信息",
      "method": "GET",
      "path": "/api/user/info",
      "status": "passed",
      "duration": 0.234,
      "error": null
    },
    {
      "id": 3,
      "name": "创建订单接口",
      "method": "POST",
      "path": "/api/order/create",
      "status": "failed",
      "duration": 1.234,
      "error": "AssertionError: 期望状态码200，实际得到400\n响应内容: {\"code\": 400, \"message\": \"参数错误\"}"
    },
    {
      "id": 4,
      "name": "更新用户信息",
      "method": "PUT",
      "path": "/api/user/update",
      "status": "passed",
      "duration": 0.456,
      "error": null
    },
    {
      "id": 5,
      "name": "删除订单",
      "method": "DELETE",
      "path": "/api/order/delete",
      "status": "skipped",
      "duration": 0,
      "error": "跳过原因: 依赖前置用例失败"
    }
  ]
}
```

## 字段详细说明

### 1. meta（元信息对象）

| 字段名 | 类型 | 必填 | 说明 | 示例 |
|--------|------|------|------|------|
| executionTime | String | 是 | 测试执行开始时间 | "2024-01-15 14:30:00" |
| reportTime | String | 是 | 报告生成时间 | "2024-01-15 14:35:00" |
| totalDuration | Number | 是 | 所有测试用例总耗时（秒） | 125.5 |

### 2. summary（统计信息对象）

| 字段名 | 类型 | 必填 | 说明 | 约束 |
|--------|------|------|------|------|
| total | Integer | 是 | 总用例数 | >= 0 |
| passed | Integer | 是 | 通过用例数 | >= 0, <= total |
| failed | Integer | 是 | 失败用例数 | >= 0, <= total |
| skipped | Integer | 是 | 跳过用例数 | >= 0, <= total |
| error | Integer | 是 | 错误用例数 | >= 0, <= total |

**注意**：`passed + failed + skipped + error` 应该等于 `total`

### 3. testCases（测试用例数组）

每个测试用例对象包含以下字段：

| 字段名 | 类型 | 必填 | 说明 | 可选值/格式 |
|--------|------|------|------|------------|
| id | Integer | 是 | 用例唯一标识 | 正整数 |
| name | String | 是 | 用例名称/描述 | 任意字符串 |
| method | String | 是 | HTTP请求方法 | GET, POST, PUT, DELETE, PATCH |
| path | String | 是 | 接口路径 | 以 / 开头的路径字符串 |
| status | String | 是 | 执行状态 | passed, failed, skipped, error |
| duration | Number | 是 | 执行耗时（秒） | >= 0 |
| error | String/null | 否 | 错误信息 | 失败或错误时提供，其他情况为 null |

## 状态值说明

### status 字段可选值

- **passed**: 测试通过
- **failed**: 测试失败（断言失败等）
- **skipped**: 测试跳过（依赖用例失败、条件不满足等）
- **error**: 测试错误（异常、网络错误等）

### method 字段可选值

- **GET**: GET 请求
- **POST**: POST 请求
- **PUT**: PUT 请求
- **DELETE**: DELETE 请求
- **PATCH**: PATCH 请求

## 使用方式

### 方式一：在 HTML 中直接定义数据

在 HTML 文件的 `<script>` 标签中定义全局变量：

```html
<script>
  window.testReportData = {
    meta: { ... },
    summary: { ... },
    testCases: [ ... ]
  };
</script>
```

### 方式二：通过外部 JSON 文件加载

```javascript
fetch('test_report_data.json')
  .then(response => response.json())
  .then(data => {
    window.testReportData = data;
    renderReport(data);
  });
```

### 方式三：Python 生成报告示例

```python
import json
from datetime import datetime

def generate_report(test_results):
    """生成测试报告数据"""
    report_data = {
        "meta": {
            "executionTime": test_results.get("start_time", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            "reportTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "totalDuration": test_results.get("total_duration", 0)
        },
        "summary": {
            "total": len(test_results.get("cases", [])),
            "passed": sum(1 for c in test_results.get("cases", []) if c.get("status") == "passed"),
            "failed": sum(1 for c in test_results.get("cases", []) if c.get("status") == "failed"),
            "skipped": sum(1 for c in test_results.get("cases", []) if c.get("status") == "skipped"),
            "error": sum(1 for c in test_results.get("cases", []) if c.get("status") == "error")
        },
        "testCases": [
            {
                "id": idx + 1,
                "name": case.get("name", ""),
                "method": case.get("method", "GET"),
                "path": case.get("path", ""),
                "status": case.get("status", "error"),
                "duration": case.get("duration", 0),
                "error": case.get("error")
            }
            for idx, case in enumerate(test_results.get("cases", []))
        ]
    }
    
    # 生成 HTML 报告
    with open("templates/report_template.html", "r", encoding="utf-8") as f:
        html_template = f.read()
    
    # 将数据嵌入到 HTML 中
    html_content = html_template.replace(
        "const testReportData = {",
        f"const testReportData = {json.dumps(report_data, ensure_ascii=False, indent=2)};"
    )
    
    with open("test_report.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    return report_data

# 使用示例
test_results = {
    "start_time": "2024-01-15 14:30:00",
    "total_duration": 125.5,
    "cases": [
        {
            "name": "用户登录接口测试",
            "method": "POST",
            "path": "/api/user/login",
            "status": "passed",
            "duration": 0.523,
            "error": None
        },
        # ... 更多用例
    ]
}

generate_report(test_results)
```

## 数据验证

在渲染前建议进行数据验证：

```javascript
function validateReportData(data) {
  const errors = [];
  
  // 验证 meta
  if (!data.meta) errors.push("缺少 meta 字段");
  if (!data.meta.executionTime) errors.push("缺少 executionTime");
  if (!data.meta.reportTime) errors.push("缺少 reportTime");
  if (typeof data.meta.totalDuration !== 'number') errors.push("totalDuration 必须是数字");
  
  // 验证 summary
  if (!data.summary) errors.push("缺少 summary 字段");
  const { total, passed, failed, skipped, error } = data.summary;
  if (passed + failed + skipped + error !== total) {
    errors.push("summary 统计数字不匹配");
  }
  
  // 验证 testCases
  if (!Array.isArray(data.testCases)) errors.push("testCases 必须是数组");
  
  return errors;
}
```

## 注意事项

1. **时间格式**：时间字符串必须遵循 `YYYY-MM-DD HH:mm:ss` 格式
2. **状态一致性**：summary 中的统计数字必须与 testCases 中的实际状态一致
3. **错误信息**：error 字段在 status 为 `passed` 时应该为 `null`
4. **ID 唯一性**：testCases 中每个用例的 id 应该是唯一的
5. **字符编码**：所有字符串应使用 UTF-8 编码，支持中文
6. **数据完整性**：建议在生成报告前验证数据的完整性和正确性
