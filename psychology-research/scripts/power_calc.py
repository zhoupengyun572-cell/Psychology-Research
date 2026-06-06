#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
效应量与样本量计算器

支持的检验类型:
  - independent_t: 独立样本 t 检验
  - paired_t: 配对样本 t 检验
  - oneway_anova: 单因素方差分析
  - factorial: 多因素被试间方差分析
  - correlation: Pearson 相关
  - regression: 多元回归

使用: python power_calc.py --design <test> --power <power> --alpha <alpha> --effect <es> [其他参数]
"""

import argparse
import math
import sys


def cohen_d_pooled_sd_to_f(d, n_groups, ratio=None):
    """将 Cohen's d 转换为 ANOVA 的 f"""
    if ratio is None:
        return d / math.sqrt(2 * n_groups)
    return d / math.sqrt(n_groups * (1 + ratio) / ratio)


def z_alpha(alpha, two_tailed=True):
    """返回给定 alpha 的标准正态临界值"""
    if two_tailed:
        p = 1 - alpha / 2
    else:
        p = 1 - alpha
    # 使用近似公式
    return stats_norm_ppf(p)


def z_beta(power):
    """返回给定 power 的标准正态临界值"""
    return stats_norm_ppf(power)


def stats_norm_ppf(p):
    """标准正态分布的百分位数（近似）"""
    # 使用有理近似 (Abramowitz & Stegun)
    if p <= 0 or p >= 1:
        raise ValueError("p must be in (0, 1)")

    q = p - 0.5
    if abs(q) <= 0.425:
        r = 0.180625 - q * q
        val = q * (((((((2.5090809287301226727e+3 * r +
                         3.3430575583588128105e+4) * r +
                        6.7265770927008700853e+4) * r +
                       4.5921953931549871457e+4) * r +
                      1.3731693765509461125e+4) * r +
                     1.9715909503065514427e+3) * r +
                    1.3314166789178437745e+2) * r +
                   3.3871328727963666080e+0)
    else:
        if q > 0:
            r = 1 - p
        else:
            r = p

        r = math.sqrt(-math.log(r))
        if r <= 5.0:
            r -= 1.6
            val = (((((((7.74545014278341407640e-4 * r +
                         2.27238449892691845833e-2) * r +
                        2.41780725177450611770e-1) * r +
                       1.27045825245236838258e+0) * r +
                      3.64784832476320460504e+0) * r +
                     5.76949722146069140550e+0) * r +
                    4.63033784615654529590e+0) * r +
                   1.42343711074968357734e+0)
        else:
            r -= 5.0
            val = (((((((2.01033439929228813265e-7 * r +
                         2.71155556874348757815e-5) * r +
                        1.24266094738807843860e-3) * r +
                       2.65321895265761230930e-2) * r +
                      2.96560571828504891230e-1) * r +
                     1.78482653991729133580e+0) * r +
                    5.46378491116411436990e+0) * r +
                   6.65790464350110377720e+0)

        if q < 0:
            val = -val

    return val


def power_t_independent(d, n1, n2=None, alpha=0.05):
    """独立样本 t 检验的 Power 计算"""
    if n2 is None:
        n2 = n1
    df = n1 + n2 - 2
    ncp = d * math.sqrt((n1 * n2) / (n1 + n2))
    t_crit = stats_norm_ppf(1 - alpha / 2)
    power = 1 - stats_norm_cdf(t_crit - ncp) + stats_norm_cdf(-t_crit - ncp)
    return power


def stats_norm_cdf(x):
    """标准正态分布的累积分布函数（近似）"""
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def sample_size_t_independent(d, power=0.80, alpha=0.05, ratio=1.0):
    """独立样本 t 检验的样本量计算"""
    z_a = z_alpha(alpha)
    z_b = z_beta(power)
    n2 = ((z_a + z_b) ** 2 * (1 + 1 / ratio)) / (d ** 2)
    n1 = n2 * ratio
    return math.ceil(n1), math.ceil(n2)


def sample_size_paired_t(d, power=0.80, alpha=0.05):
    """配对样本 t 检验的样本量计算"""
    z_a = z_alpha(alpha)
    z_b = z_beta(power)
    n = ((z_a + z_b) / d) ** 2
    return math.ceil(n)


def sample_size_oneway_anova(f, k, power=0.80, alpha=0.05):
    """单因素 ANOVA 的样本量计算（近似，使用非中心 F 的正态近似）"""
    # 简化近似
    z_a = z_alpha(alpha)
    z_b = z_beta(power)
    # 非中心参数的近似
    phi = f * math.sqrt(k)
    n_per_group = math.ceil(((z_a + z_b) / phi) ** 2 * (k - 1) + 1)
    return n_per_group * k, n_per_group


def sample_size_correlation(r, power=0.80, alpha=0.05):
    """Pearson 相关的样本量计算（Fisher z 变换）"""
    z_a = z_alpha(alpha)
    z_b = z_beta(power)
    z_r = 0.5 * math.log((1 + r) / (1 - r))
    n = ((z_a + z_b) / z_r) ** 2 + 3
    return math.ceil(n)


def sample_size_regression(f2, n_predictors, power=0.80, alpha=0.05):
    """多元回归的样本量计算"""
    z_a = z_alpha(alpha)
    z_b = z_beta(power)
    n = ((z_a + z_b) ** 2) / f2 + n_predictors + 1
    return math.ceil(n)


def sample_size_factorial(f, design, power=0.80, alpha=0.05):
    """多因素被试间 ANOVA 的样本量计算"""
    factors = [int(x) for x in design.split(",")]
    total_cells = 1
    for f_levels in factors:
        total_cells *= f_levels

    z_a = z_alpha(alpha)
    z_b = z_beta(power)

    # 交互作用的自由度 (乘积项)
    df_interaction = 1
    for f_levels in factors:
        df_interaction *= (f_levels - 1)

    # 简化近似
    n_per_cell = math.ceil(((z_a + z_b) / f) ** 2 * (df_interaction / total_cells) + total_cells)
    total_n = n_per_cell * total_cells

    return total_n, n_per_cell


EFFECT_SIZE_REFERENCE = {
    "social_psychology": {
        "description": "社会心理学典型效应量 (Richard et al., 2003; Gignac & Szodorai, 2016)",
        "r": 0.21,
        "d": 0.43,
        "f": 0.22,
    },
    "clinical_psychology": {
        "description": "临床心理学典型效应量 (Lipsey & Wilson, 1993)",
        "r": 0.20,
        "d": 0.35,
        "f": 0.18,
    },
    "personality": {
        "description": "人格心理学典型效应量 (Gignac & Szodorai, 2016)",
        "r": 0.20,
        "d": 0.40,
        "f": 0.20,
    },
    "cognitive": {
        "description": "认知/实验心理学典型效应量 (更大)",
        "r": 0.30,
        "d": 0.60,
        "f": 0.30,
    },
    "educational": {
        "description": "教育心理学干预 (Hattie, 2009)",
        "r": 0.20,
        "d": 0.40,
        "f": 0.20,
    },
}


def format_result(test_type, params, result):
    """格式化输出结果"""
    print()
    print("=" * 60)
    print("  样本量规划结果")
    print("=" * 60)
    print(f"  检验类型:    {test_type}")
    for k, v in params.items():
        print(f"  {k}:  {v}")
    print("-" * 60)

    if isinstance(result, tuple):
        for i, (label, val) in enumerate(zip(
            ["总样本量 (Total N)", "每组样本量 (N per group)", "每组样本量 (N per cell)"],
            result
        )):
            print(f"  {label}:  {val}")
    else:
        print(f"  所需样本量 (N):  {result}")

    print("=" * 60)
    print()

    # 给出建议
    if test_type in ["independent_t", "oneway_anova", "factorial"]:
        total = result[0] if isinstance(result, tuple) else result
        # 考虑 10% 流失
        print(f"  建议: 考虑 10% 被试流失率，建议招募约 {math.ceil(total * 1.1)} 名被试")
        print()


def main():
    parser = argparse.ArgumentParser(
        description="心理学研究样本量计算器 (Power Analysis)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python power_calc.py --design independent_t --power 0.80 --alpha 0.05 --effect 0.50
  python power_calc.py --design paired_t --power 0.80 --alpha 0.05 --effect 0.35
  python power_calc.py --design oneway_anova --power 0.80 --alpha 0.05 --effect 0.25 --groups 3
  python power_calc.py --design correlation --power 0.80 --alpha 0.05 --effect 0.20
  python power_calc.py --design regression --power 0.80 --alpha 0.05 --effect 0.15 --predictors 5
  python power_calc.py --design factorial --power 0.80 --alpha 0.05 --effect 0.15 --factors "2,2"
  python power_calc.py --reference  # 显示效应量参考值
        """
    )

    parser.add_argument("--design", type=str,
                        choices=["independent_t", "paired_t", "oneway_anova",
                                 "factorial", "correlation", "regression"],
                        help="检验类型")
    parser.add_argument("--power", type=float, default=0.80,
                        help="目标统计检验力 (默认 0.80)")
    parser.add_argument("--alpha", type=float, default=0.05,
                        help="显著性水平 (默认 0.05, two-tailed)")
    parser.add_argument("--effect", type=float,
                        help="效应量 (d / f / r / f^2)")
    parser.add_argument("--groups", type=int, default=2,
                        help="分组数量 (用于 ANOVA)")
    parser.add_argument("--predictors", type=int, default=1,
                        help="预测变量数量 (用于回归)")
    parser.add_argument("--ratio", type=float, default=1.0,
                        help="组间样本比 n1:n2 (默认 1:1)")
    parser.add_argument("--factors", type=str, default="2,2",
                        help="因素设计, 如 '2,3' 表示 2×3 (=6组)")
    parser.add_argument("--reference", action="store_true",
                        help="显示效应量参考值")

    args = parser.parse_args()

    if args.reference:
        print()
        print("=" * 60)
        print("  心理学各子领域的典型效应量参考值")
        print("=" * 60)
        print()
        print(f"  {'子领域':<20} {'r':>8} {'d':>8} {'f':>8}")
        print("  " + "-" * 48)
        for field, values in EFFECT_SIZE_REFERENCE.items():
            print(f"  {values['description']:<20} {values['r']:>8.2f} {values['d']:>8.2f} {values['f']:>8.2f}")
        print()
        print(f"  来源: Richard, F. D., Bond, C. F., & Stokes-Zoota, J. J. (2003).")
        print(f"         Review of General Psychology, 7(4), 331-363.")
        print(f"         Gignac, G. E., & Szodorai, E. T. (2016).")
        print(f"         Personality and Individual Differences, 102, 74-78.")
        print()
        return

    if args.design is None:
        parser.error("需要指定 --design 参数，或使用 --reference 查看参考值")

    if args.effect is None:
        print("  提示: 未指定效应量。以下是典型参考值:")
        print(f"    社会心理学: d ≈ 0.43, r ≈ 0.21, f ≈ 0.22")
        print(f"    临床心理学: d ≈ 0.35, r ≈ 0.20, f ≈ 0.18")
        print(f"    认知/实验:  d ≈ 0.60, r ≈ 0.30, f ≈ 0.30")
        print(f"  请使用 --effect 参数指定效应量，或使用 --reference 查看更多")
        sys.exit(1)

    params = {
        "目标 Power": args.power,
        "Alpha (双侧)": args.alpha,
        "效应量": args.effect,
    }

    if args.design == "independent_t":
        params["组间比 (n1:n2)"] = args.ratio
        result = sample_size_t_independent(args.effect, args.power, args.alpha, args.ratio)
        format_result("独立样本 t 检验", params, result)

    elif args.design == "paired_t":
        result = sample_size_paired_t(args.effect, args.power, args.alpha)
        params["效应量"] = f"d = {args.effect}"
        format_result("配对样本 t 检验", params, result)

    elif args.design == "oneway_anova":
        params["组数"] = args.groups
        params["效应量"] = f"f = {args.effect}"
        result = sample_size_oneway_anova(args.effect, args.groups, args.power, args.alpha)
        format_result("单因素方差分析", params, result)

    elif args.design == "factorial":
        params["因素设计"] = args.factors
        params["效应量"] = f"f = {args.effect} (交互作用)"
        result = sample_size_factorial(args.effect, args.factors, args.power, args.alpha)
        format_result(f"多因素方差分析 ({args.factors})", params, result)

    elif args.design == "correlation":
        params["效应量"] = f"r = {args.effect}"
        result = sample_size_correlation(args.effect, args.power, args.alpha)
        format_result("Pearson 相关分析", params, result)

    elif args.design == "regression":
        params["预测变量数"] = args.predictors
        params["效应量"] = f"f² = {args.effect}"
        result = sample_size_regression(args.effect, args.predictors, args.power, args.alpha)
        format_result("多元回归", params, result)


if __name__ == "__main__":
    main()
