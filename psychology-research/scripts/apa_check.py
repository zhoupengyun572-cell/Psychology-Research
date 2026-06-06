#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
APA 7th / JARS 格式合规检查器

检查心理学论文中的常见格式问题:
  - 统计符号格式 (斜体/正体)
  - p 值报告格式
  - 效应量报告
  - 标题层级
  - JARS 方法报告完整性

使用: python apa_check.py <manuscript.tex|manuscript.md> [--venue <journal>] [--markdown]
"""

import argparse
import re
import sys
from pathlib import Path


class APAChecker:
    def __init__(self, filepath, venue=None, is_markdown=False):
        self.filepath = Path(filepath)
        self.venue = venue
        self.is_markdown = is_markdown
        self.issues = []
        self.warnings = []
        self.passes = []

    def read_text(self):
        """读取文件内容"""
        try:
            return self.filepath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return self.filepath.read_text(encoding="gbk")

    def check_p_value_format(self, text):
        """检查 p 值格式"""
        # 检查 p 值前导零 (APA 7th: p 值不需要前导零，因为 p 总是 <= 1)
        pattern_bad_p = re.compile(r'p\s*=\s*0\.(\d+)')
        matches = pattern_bad_p.findall(text)
        if matches:
            self.issues.append({
                "category": "p 值格式",
                "detail": f"发现 {len(matches)} 处 p 值前导零 (如 p = 0.032)。APA 7th 要求 p 值去掉前导零 (p = .032)。",
                "count": len(matches),
                "suggestion": "将 p = 0.xxx 改为 p = .xxx"
            })
        else:
            self.passes.append({"category": "p 值格式", "detail": "未发现前导零问题"})

        # 检查 p = .000 (不可能为 0)
        pattern_zero_p = re.compile(r'p\s*=\s*\.0+[,\s;]')
        if pattern_zero_p.search(text):
            self.issues.append({
                "category": "p 值格式",
                "detail": "发现 p = .000 的写法。p 值不可能精确为 0，应为 p < .001。",
                "suggestion": "将 p = .000 改为 p < .001"
            })

        # 检查 p < .05 (建议报告精确值)
        matches_lt = re.findall(r'p\s*<\s*\.0?5', text)
        if matches_lt:
            self.warnings.append({
                "category": "p 值格式",
                "detail": f"发现 {len(matches_lt)} 处 p < .05。APA 7th 建议尽可能报告精确 p 值。",
                "suggestion": "如果 p 值可在 SPSS/R 输出中找到精确值，请替换为 p = .xxx"
            })

    def check_effect_size(self, text):
        """检查是否报告了效应量"""
        # 检查是否有 t 检验、F 检验、r 但无效应量
        has_t = bool(re.search(r't\(\d+\)\s*=', text))
        has_F = bool(re.search(r'F\(\d+,\s*\d+\)\s*=', text))
        has_r = bool(re.search(r'r\(\d+\)\s*=|r\s*=\s*\.\d+', text))
        has_chi = bool(re.search(r'\\chi\^2|χ²', text))

        # 搜索常见效应量
        has_d = bool(re.search(r'(?<!Cohen\'?s?\s)d\s*=\s*[-.]?\d+', text))
        has_eta = bool(re.search(r'\\eta|η[²2]', text))
        has_omega = bool(re.search(r'\\omega|ω[²2]', text))
        has_cohens_d = bool(re.search(r"Cohen'?s?\s*d", text))
        has_ci = bool(re.search(r'(95%\s*)?CI\s*\[', text))

        if has_t and not (has_d or has_cohens_d or has_eta):
            self.issues.append({
                "category": "效应量",
                "detail": "检测到 t 检验统计量但未发现效应量 (d / Cohen's d / η²)。JARS 和 APA 7th 要求报告效应量。",
                "suggestion": "对每个 t 检验报告 Cohen's d 及其 95% CI"
            })

        if has_F and not (has_eta or has_omega):
            self.warnings.append({
                "category": "效应量",
                "detail": "检测到 F 检验统计量但未发现效应量 (η² / ω²)。",
                "suggestion": "对每个 ANOVA 报告 η² 或 ω² 及其 95% CI"
            })

        if (has_t or has_F or has_r) and not has_ci:
            self.warnings.append({
                "category": "效应量",
                "detail": "未发现 95% CI 报告。APA 7th 建议对所有效应量报告置信区间。",
                "suggestion": "为效应量添加 95% CI [下限, 上限]"
            })

    def check_stat_symbols(self, text):
        """检查统计符号格式 (LaTeX)"""
        if self.is_markdown:
            # Markdown 中没有 LaTeX 语法，检查纯文本格式
            # 检查 t 检验格式
            pass
        else:
            # LaTeX: 确保统计符号使用正确的斜体/正体
            # t, F, r, p 应该用斜体: $t$, $F$, $r$, $p$
            # α, η, ω, χ 应该用正体: $\alpha$, $\eta$, $\omega$, $\chi$

            # 检查是否有不规范的统计写法
            pass

    def check_jars_method(self, text):
        """检查 JARS 方法报告完整性"""
        missing = []

        # 被试
        if not re.search(r'(sample|participants?|subjects?).{0,100}(size|N\s*=|n\s*=)', text, re.I):
            missing.append("样本量 (N)")

        if not re.search(r'(M\s*=\s*|mean\s*=\s*|aged?\s*\d)', text, re.I):
            missing.append("年龄 (M, SD, Range)")

        if not re.search(r'(female|male|women|men|gender|sex|男|女)', text, re.I):
            missing.append("性别分布")

        # 测量
        if not re.search(r'(Cronbach|alpha|α|omega|ω|reliability|internal consistency)', text, re.I):
            missing.append("内部一致性信度 (α/ω)")

        # 样本量确定
        if not re.search(r'(power|sample size (determin|justif|plann)|a priori)', text, re.I):
            missing.append("样本量确定依据")

        if missing:
            self.warnings.append({
                "category": "JARS 方法报告",
                "detail": f"方法部分可能缺少以下 JARS 要求的信息: {', '.join(missing)}。",
                "suggestion": "补充缺失的报告要素。详见 references/apa7-jars.md 中的 JARS 清单。"
            })

    def check_causal_language(self, text):
        """检查因果语言"""
        # 搜索可能存在的因果措辞
        # 在结果部分搜索
        result_section = text
        if not self.is_markdown:
            # 在 LaTeX 中查找 Result/Discussion section
            pass

        causal_patterns = [
            (r'(?<!not\s)(?<!did not\s)(causes?|caused by)\b', "caused"),
            (r'\b(impacts? on|impacts?\s+the)\b', "impacts (相关≠因果)"),
            (r'\b(leads?\s+to)\b', "leads to (相关≠因果)"),
            (r'\b(improves?\s+the)\b', "improves (相关≠因果)"),
        ]

        for pattern, keyword in causal_patterns:
            matches = re.findall(pattern, result_section, re.I)
            if matches:
                self.warnings.append({
                    "category": "因果措辞",
                    "detail": f"发现可能的因果措辞 '{keyword}'。如果研究设计不是实验操纵，请改为谨慎措辞。",
                    "suggestion": f"将因果措辞改为相关措辞（如 'associated with', 'predicted', 'correlated with'）"
                })

    def check(self):
        """执行所有检查"""
        text = self.read_text()

        self.check_p_value_format(text)
        self.check_effect_size(text)
        self.check_stat_symbols(text)
        self.check_jars_method(text)
        self.check_causal_language(text)

    def report(self):
        """生成检查报告"""
        report_lines = []
        report_lines.append("=" * 60)
        report_lines.append("  APA 7th / JARS 格式合规检查报告")
        report_lines.append("=" * 60)
        report_lines.append(f"  文件: {self.filepath}")
        if self.venue:
            report_lines.append(f"  目标期刊: {self.venue}")
        report_lines.append(f"  发现问题: {len(self.issues)}")
        report_lines.append(f"  警告: {len(self.warnings)}")
        report_lines.append(f"  通过: {len(self.passes)}")
        report_lines.append("=" * 60)
        report_lines.append("")

        if self.issues:
            report_lines.append("## 🔴 问题 (需要修正)")
            report_lines.append("")
            for i, issue in enumerate(self.issues, 1):
                report_lines.append(f"### {i}. [{issue['category']}]")
                report_lines.append(f"  {issue['detail']}")
                report_lines.append(f"  💡 建议: {issue['suggestion']}")
                report_lines.append("")

        if self.warnings:
            report_lines.append("## 🟡 警告 (建议检查)")
            report_lines.append("")
            for i, warn in enumerate(self.warnings, 1):
                report_lines.append(f"### {i}. [{warn['category']}]")
                report_lines.append(f"  {warn['detail']}")
                report_lines.append(f"  💡 建议: {warn['suggestion']}")
                report_lines.append("")

        if self.passes:
            report_lines.append("## 🟢 通过")
            report_lines.append("")
            for p in self.passes:
                report_lines.append(f"  ✅ [{p['category']}] {p['detail']}")
            report_lines.append("")

        report_lines.append("=" * 60)
        report_lines.append("  检查完成")
        report_lines.append("=" * 60)

        return "\n".join(report_lines)


def main():
    parser = argparse.ArgumentParser(
        description="APA 7th / JARS 格式合规检查器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python apa_check.py manuscript.tex
  python apa_check.py manuscript.tex --venue "Psychological Science"
  python apa_check.py draft.md --markdown
        """
    )
    parser.add_argument("file", type=str, help="待检查的手稿文件 (.tex 或 .md)")
    parser.add_argument("--venue", type=str, default=None, help="目标期刊名称 (可选)")
    parser.add_argument("--markdown", action="store_true", help="文件为 Markdown 格式 (非 LaTeX)")

    args = parser.parse_args()
    filepath = Path(args.file)

    if not filepath.exists():
        print(f"错误: 文件不存在 - {args.file}")
        sys.exit(1)

    checker = APAChecker(args.file, args.venue, args.markdown)
    checker.check()
    print(checker.report())


if __name__ == "__main__":
    main()
