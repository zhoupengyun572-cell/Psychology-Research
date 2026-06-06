# 统计分析代码模板

心理学常用分析的 R / Python / SPSS 代码模板。在 Phase 4 制定分析计划后，选择对应模板修改即可使用。

---

## R 模板

### 描述统计与相关矩阵

```r
library(psych)
library(corrplot)

# 描述统计表
desc <- describe(df[, c("var1", "var2", "var3")])
print(desc)

# 相关矩阵（含均值、标准差）
cor_table <- corr.test(df[, c("var1", "var2", "var3")], use = "pairwise")
print(cor_table$r, digits = 3)
print(cor_table$p, digits = 3)

# 可视化
corrplot(cor_table$r, method = "color", type = "upper",
         addCoef.col = "black", tl.col = "black", diag = FALSE)
```

### 独立样本 t 检验

```r
# 前提检验
car::leveneTest(dv ~ group, data = df)  # 方差齐性
shapiro.test(df$dv[df$group == "A"])     # 正态性（分组）

# t 检验（Welch 校正默认）
t.test(dv ~ group, data = df, var.equal = FALSE)

# 效应量
effectsize::cohens_d(dv ~ group, data = df)
```

### 配对样本 t 检验

```r
t.test(df$pre, df$post, paired = TRUE)
effectsize::cohens_d(df$pre, df$post, paired = TRUE)
```

### 单因素被试间 ANOVA

```r
model <- aov(dv ~ group, data = df)
summary(model)

# 效应量
effectsize::eta_squared(model)

# 事后比较（Bonferroni）
pairwise.t.test(df$dv, df$group, p.adjust.method = "bonferroni")

# 或 Tukey HSD
TukeyHSD(model)
```

### 多因素 ANOVA

```r
model <- aov(dv ~ factorA * factorB, data = df)
summary(model)
effectsize::eta_squared(model)

# 简单效应分析（交互显著时）
library(emmeans)
emm <- emmeans(model, ~ factorA | factorB)
pairs(emm, adjust = "bonferroni")
```

### 重复测量 ANOVA

```r
library(ez)
model <- ezANOVA(data = df_long, dv = dv, wid = subject_id,
                 within = .(time), between = .(group),
                 detailed = TRUE, type = 3)
print(model)
```

### 线性回归

```r
model <- lm(dv ~ iv1 + iv2 + iv3, data = df)
summary(model)

# 标准化系数
lm.beta::lm.beta(model)

# 共线性诊断
car::vif(model)

# 残差诊断
par(mfrow = c(2, 2)); plot(model); par(mfrow = c(1, 1))
```

### 层次回归

```r
model1 <- lm(dv ~ control1 + control2, data = df)
model2 <- lm(dv ~ control1 + control2 + iv, data = df)
anova(model1, model2)  # ΔR² 检验
summary(model2)$r.squared - summary(model1)$r.squared  # ΔR²
```

### 中介效应（lavaan）

```r
library(lavaan)

model <- '
  # 路径
  M ~ a * X
  Y ~ b * M + cp * X

  # 间接效应
  indirect := a * b
  total := a * b + cp
'

fit <- sem(model, data = df, se = "bootstrap", bootstrap = 5000)
summary(fit, fit.measures = TRUE, standardized = TRUE, ci = TRUE)

# Bootstrap 置信区间
parameterEstimates(fit, boot.ci.type = "bca", level = 0.95)
```

### 调节效应

```r
# 中心化
df$X_c <- scale(df$X, scale = FALSE)
df$W_c <- scale(df$W, scale = FALSE)

# 交互项
model <- lm(Y ~ X_c * W_c, data = df)
summary(model)

# 简单斜率检验
library(interactions)
sim_slopes(model, pred = X_c, modx = W_c, johnson_neyman = FALSE)

# Johnson-Neyman 显著区域
johnson_neyman(model, pred = X_c, modx = W_c)
```

### 验证性因子分析 (CFA)

```r
library(lavaan)

model <- '
  F1 =~ item1 + item2 + item3 + item4
  F2 =~ item5 + item6 + item7 + item8
'

fit <- cfa(model, data = df, estimator = "MLR")
summary(fit, fit.measures = TRUE, standardized = TRUE)

# 拟合指数汇总
fitMeasures(fit, c("chisq", "df", "pvalue", "cfi", "tli",
                    "rmsea", "rmsea.ci.lower", "rmsea.ci.upper",
                    "srmr"))
```

### 信度计算

```r
library(psych)

# Cronbach's α
alpha(df[, c("item1", "item2", "item3", "item4")])

# McDonald's ω
omega(df[, c("item1", "item2", "item3", "item4")], nfactors = 1)
```

### 测量等值检验

```r
library(lavaan)

# Configural（形态等值）
configural <- cfa(model, data = df, group = "gender")

# Metric（弱等值——载荷等值）
metric <- cfa(model, data = df, group = "gender",
              group.equal = "loadings")

# Scalar（强等值——截距等值）
scalar <- cfa(model, data = df, group = "gender",
              group.equal = c("loadings", "intercepts"))

# 比较
anova(configural, metric)
anova(metric, scalar)

# ΔCFI 标准（Cheung & Rensvold, 2002）：ΔCFI < .01 = 等值成立
```

### 多水平模型（lme4）

```r
library(lme4)

# 随机截距模型
model <- lmer(dv ~ iv1 + iv2 + (1 | group_id), data = df)
summary(model)

# 随机斜率模型
model <- lmer(dv ~ iv1 + (1 + iv1 | group_id), data = df)

# 模型比较
anova(model_random_intercept, model_random_slope)

# ICC
null_model <- lmer(dv ~ 1 + (1 | group_id), data = df)
icc <- as.numeric(VarCorr(null_model)$group_id) /
  (as.numeric(VarCorr(null_model)$group_id) + attr(VarCorr(null_model), "sc")^2)
print(icc)
```

---

## Python 模板

### 描述统计与 t 检验（pingouin）

```python
import pingouin as pg
import pandas as pd

# 描述统计
print(pg.describe(df[["var1", "var2"]]))

# 独立样本 t 检验
print(pg.ttest(df[df["group"]=="A"]["dv"], df[df["group"]=="B"]["dv"],
               correction=True))

# 配对 t 检验
print(pg.ttest(df["post"], df["pre"], paired=True))

# ANOVA
print(pg.anova(data=df, dv="dv", between="group"))

# 相关矩阵
print(pg.pairwise_corr(df[["var1", "var2", "var3"]]))
```

### 回归（statsmodels）

```python
import statsmodels.api as sm

X = df[["iv1", "iv2"]]
X = sm.add_constant(X)
y = df["dv"]

model = sm.OLS(y, X).fit()
print(model.summary())
```

---

## SPSS 语法模板

### PROCESS 中介模型（Model 4）

```spss
* 安装 PROCESS 宏后使用.
PROCESS
  /Y = dv
  /X = iv
  /M = mediator
  /MODEL = 4
  /BOOTSTRAP = 5000
  /CI = 95.
```

### PROCESS 调节模型（Model 1）

```spss
PROCESS
  /Y = dv
  /X = iv
  /W = moderator
  /MODEL = 1
  /BOOTSTRAP = 5000.
```

### 有调节的中介（Model 7）

```spss
PROCESS
  /Y = dv
  /X = iv
  /M = mediator
  /W = moderator
  /MODEL = 7
  /BOOTSTRAP = 5000.
```

---

## 功效分析前置脚本

```bash
# 使用本 skill 的 power_calc.py
python scripts/power_calc.py --design independent_t --power 0.80 --alpha 0.05 --effect 0.35
python scripts/power_calc.py --design oneway_anova --power 0.80 --alpha 0.05 --effect 0.25 --groups 3
python scripts/power_calc.py --design correlation --power 0.80 --alpha 0.05 --effect 0.20
```

---

## 相关文件
- [[method-decision.md]] — 用决策树选定方法→在此选择对应代码模板
- [[power-analysis.md]] — Power 分析的 R/Python 代码参考
- [[psychometrics.md]] — α/ω/CFA 的代码实现
