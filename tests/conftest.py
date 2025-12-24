#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pytest插件：收集测试结果并生成HTML报告
"""

import pytest
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any


def pytest_configure(config):
    """注册自定义marker，避免警告"""
    config.addinivalue_line(
        "markers", "api_method(method): 标记接口的HTTP方法"
    )
    config.addinivalue_line(
        "markers", "api_path(path): 标记接口的路径"
    )


class TestResultCollector:
    """测试结果收集器"""
    
    def __init__(self):
        self.test_results: List[Dict[str, Any]] = []
        self.start_time: datetime = None
        self.end_time: datetime = None
        self.session_duration: float = 0.0
        
    def add_test_result(self, nodeid: str, outcome: str, duration: float, 
                       error_msg: str = None, method: str = None, path: str = None):
        """添加测试结果"""
        # 从nodeid中提取测试名称
        test_name = nodeid.split("::")[-1]
        
        # 尝试从测试函数中提取接口信息（如果使用了装饰器或fixture）
        if not method:
            method = "GET"  # 默认值
        if not path:
            path = "/"  # 默认值
        
        # 清理错误信息中的控制字符，确保JSON格式正确
        cleaned_error = None
        if error_msg:
            # 将控制字符（如换行符、制表符）转换为转义序列或空格
            # 保留换行符但确保JSON格式正确
            cleaned_error = error_msg
            
        result = {
            "id": len(self.test_results) + 1,
            "name": test_name,
            "method": method,
            "path": path,
            "status": self._map_outcome_to_status(outcome),
            "duration": duration,
            "error": cleaned_error,
            "nodeid": nodeid
        }
        self.test_results.append(result)
        
    def _map_outcome_to_status(self, outcome: str) -> str:
        """将pytest的outcome映射到报告状态"""
        mapping = {
            "passed": "passed",
            "failed": "failed",
            "skipped": "skipped",
            "error": "error"
        }
        return mapping.get(outcome, "error")
    
    def get_summary(self) -> Dict[str, int]:
        """获取统计摘要"""
        summary = {
            "total": len(self.test_results),
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "error": 0
        }
        
        for result in self.test_results:
            status = result["status"]
            if status in summary:
                summary[status] += 1
                
        return summary
    
    def generate_report_data(self) -> Dict[str, Any]:
        """生成报告数据"""
        summary = self.get_summary()
        
        return {
            "meta": {
                "executionTime": self.start_time.strftime("%Y-%m-%d %H:%M:%S") if self.start_time else datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "reportTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "totalDuration": self.session_duration
            },
            "summary": summary,
            "testCases": self.test_results
        }


# 全局收集器实例
collector = TestResultCollector()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """收集每个测试用例的执行结果"""
    outcome = yield
    rep = outcome.get_result()
    
    # 收集测试结果：call阶段收集正常执行的结果，setup阶段收集跳过的结果
    if rep.when == "call" or (rep.when == "setup" and rep.outcome == "skipped"):
        duration = rep.duration or 0.0
        error_msg = None
        
        if rep.outcome == "failed":
            # 提取错误信息
            if rep.longrepr:
                error_msg = str(rep.longrepr)
            elif hasattr(rep, "longreprtext"):
                error_msg = rep.longreprtext
        elif rep.outcome == "skipped":
            # 提取跳过原因
            if hasattr(rep, "longrepr") and rep.longrepr:
                error_msg = str(rep.longrepr)
        
        # 尝试从测试函数的marker或fixture中获取接口信息
        method = "GET"
        path = "/"
        
        # 检查是否有自定义的marker
        if hasattr(item, "pytestmark"):
            for mark in item.pytestmark:
                if mark.name == "api_method":
                    method = mark.args[0] if mark.args else "GET"
                elif mark.name == "api_path":
                    path = mark.args[0] if mark.args else "/"
        
        # 检查fixture中是否有接口信息
        if hasattr(item, "funcargs"):
            if "api_method" in item.funcargs:
                method = item.funcargs["api_method"]
            if "api_path" in item.funcargs:
                path = item.funcargs["api_path"]
        
        # 尝试从测试函数名或文档字符串中提取信息
        if hasattr(item, "function"):
            func_doc = item.function.__doc__ or ""
            # 简单的解析逻辑，可以从文档字符串中提取
            # 例如："""POST /api/user/login"""
            if func_doc:
                parts = func_doc.strip().split()
                if len(parts) >= 2:
                    method = parts[0].upper()
                    path = parts[1]
        
        collector.add_test_result(
            nodeid=item.nodeid,
            outcome=rep.outcome,
            duration=duration,
            error_msg=error_msg,
            method=method,
            path=path
        )


def pytest_sessionstart(session):
    """测试会话开始"""
    collector.start_time = datetime.now()


def pytest_sessionfinish(session, exitstatus):
    """测试会话结束，生成HTML报告"""
    collector.end_time = datetime.now()
    
    if collector.start_time:
        duration = (collector.end_time - collector.start_time).total_seconds()
        collector.session_duration = duration
    
    # 生成报告数据
    report_data = collector.generate_report_data()
    
    # 获取项目根目录
    project_root = Path(__file__).parent.parent
    
    # 生成HTML报告
    html_report_path = generate_html_report(report_data)
    
    # 确保reports目录存在
    reports_dir = project_root / "reports"
    reports_dir.mkdir(exist_ok=True)
    
    # 可选：保存JSON数据
    json_file = reports_dir / "test_report_data.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(report_data, f, ensure_ascii=False, indent=2)
    
    # 获取统计信息
    summary = report_data.get("summary", {})
    total = summary.get("total", 0)
    passed = summary.get("passed", 0)
    failed = summary.get("failed", 0)
    skipped = summary.get("skipped", 0)
    error = summary.get("error", 0)
    
    # 计算通过率
    pass_rate = (passed / total * 100) if total > 0 else 0
    
    # 获取当前工作目录，用于显示相对路径
    try:
        cwd = Path.cwd()
        if html_report_path:
            try:
                rel_path = html_report_path.relative_to(cwd)
            except ValueError:
                rel_path = html_report_path
        else:
            rel_path = None
    except Exception:
        rel_path = None
    
    # 增强的日志输出
    print("\n" + "="*80)
    print(" " * 20 + "📊 测试报告生成完成")
    print("="*80)
    
    # 测试统计信息
    print("\n【测试统计】")
    print(f"  总用例数: {total}")
    print(f"  ✅ 通过:   {passed} ({pass_rate:.1f}%)")
    if failed > 0:
        print(f"  ❌ 失败:   {failed}")
    if skipped > 0:
        print(f"  ⏭  跳过:   {skipped}")
    if error > 0:
        print(f"  ⚠️  错误:   {error}")
    print(f"  总耗时:   {report_data['meta']['totalDuration']:.2f}秒")
    
    # 报告路径信息
    print("\n【报告路径】")
    if html_report_path and html_report_path.exists():
        print(f"  📄 HTML报告:")
        print(f"     绝对路径: {html_report_path.absolute()}")
        if rel_path and str(rel_path) != str(html_report_path.absolute()):
            print(f"     相对路径: {rel_path}")
        print(f"     文件大小: {html_report_path.stat().st_size / 1024:.2f} KB")
        
        # 根据操作系统显示打开命令
        import platform
        system = platform.system()
        display_path = str(rel_path) if rel_path and str(rel_path) != str(html_report_path.absolute()) else str(html_report_path.absolute())
        if system == "Darwin":  # macOS
            print(f"\n  💡 打开报告: open {display_path}")
        elif system == "Linux":
            print(f"\n  💡 打开报告: xdg-open {display_path}")
        elif system == "Windows":
            print(f"\n  💡 打开报告: start {display_path}")
    else:
        print("  ⚠️  HTML报告生成失败")
    
    print(f"\n  📋 JSON数据:")
    print(f"     绝对路径: {json_file.absolute()}")
    if rel_path:
        json_rel = json_file.relative_to(cwd) if json_file.is_relative_to(cwd) else json_file
        print(f"     相对路径: {json_rel}")
    print(f"     文件大小: {json_file.stat().st_size / 1024:.2f} KB")
    
    print("\n" + "="*80 + "\n")


def generate_html_report(report_data: Dict[str, Any]):
    """生成HTML报告文件"""
    # 获取项目根目录（conftest.py在tests/目录下，需要向上两级）
    project_root = Path(__file__).parent.parent
    
    # 读取模板文件
    template_path = project_root / "templates" / "report_template.html"
    
    if not template_path.exists():
        print(f"警告: 模板文件不存在: {template_path}")
        return
    
    with open(template_path, "r", encoding="utf-8") as f:
        html_template = f.read()
    
    # 将数据嵌入到HTML中
    # 使用ensure_ascii=False保持中文
    # 关键：使用separators参数压缩JSON为单行，避免换行符问题
    json_data = json.dumps(report_data, ensure_ascii=False, separators=(',', ':'))
    
    # 验证JSON格式是否正确
    try:
        json.loads(json_data)
    except json.JSONDecodeError as e:
        print(f"警告: 生成的JSON数据格式有误: {e}")
    
    # 将JSON字符串转换为JavaScript字符串字面量
    # 使用json.dumps再次转义，确保在JavaScript字符串中正确显示
    json_js_string = json.dumps(json_data, ensure_ascii=False)
    
    # 替换模板中的测试数据
    import re
    
    # 方法1: 直接在<script>标签后插入数据定义（最安全的方法）
    # 查找<script>标签的位置
    script_start = html_template.find('<script>')
    if script_start >= 0:
        # 在script标签后插入数据定义
        insert_pos = script_start + len('<script>')
        data_script = f'''
        // 加载测试报告数据
        try {{
            window.testReportData = JSON.parse({json_js_string});
            console.log('✅ 测试报告数据加载成功');
        }} catch (e) {{
            console.error('❌ 测试报告数据解析失败:', e);
            window.testReportData = null;
        }}
        const testReportData = window.testReportData;
    
    '''
        html_content = html_template[:insert_pos] + data_script + html_template[insert_pos:]
        
        # 移除模板中的示例数据定义（如果存在）
        pattern = r'const testReportData = \{[\s\S]*?\n        \};'
        html_content = re.sub(pattern, '', html_content, flags=re.MULTILINE | re.DOTALL)
    else:
        # 如果找不到script标签，使用原来的方法
        pattern = r'const testReportData = \{[\s\S]*?\n        \};'
        replacement = f'''        // 加载测试报告数据
        try {{
            window.testReportData = JSON.parse({json_js_string});
            console.log('✅ 测试报告数据加载成功');
        }} catch (e) {{
            console.error('❌ 测试报告数据解析失败:', e);
            window.testReportData = null;
        }}
        const testReportData = window.testReportData;'''
        html_content = re.sub(pattern, replacement, html_template, flags=re.MULTILINE | re.DOTALL)
    
    # 方法2: 如果没找到（可能格式不同），尝试在script标签开始后添加
    if html_content == html_template or 'window.testReportData' not in html_content:
        # 查找 <script> 标签后的位置
        script_start = html_template.find('<script>')
        if script_start >= 0:
            # 在script标签后添加数据定义
            insert_pos = script_start + len('<script>')
            data_script = f'\n        window.testReportData = {json_data};\n        const testReportData = window.testReportData;\n    '
            html_content = html_template[:insert_pos] + data_script + html_template[insert_pos:]
        else:
            # 最后的方法：在 DOMContentLoaded 之前添加
            dom_loaded_pattern = r'(window\.addEventListener\([\'"]DOMContentLoaded[\'"]\s*,\s*function\(\)\s*\{)'
            if re.search(dom_loaded_pattern, html_content):
                data_script = f'        window.testReportData = {json_data};\n        const testReportData = window.testReportData;\n        \n        '
                html_content = re.sub(
                    dom_loaded_pattern,
                    data_script + r'\1',
                    html_content
                )
    
    # 确保reports目录存在
    reports_dir = project_root / "reports"
    reports_dir.mkdir(exist_ok=True)
    
    # 保存报告
    report_path = reports_dir / "test_report.html"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    # 返回报告路径，供调用者使用
    return report_path

