---
title: "LaTeX 数学公式与 KaTeX 本地渲染示例"
date: 2026-09-02T16:45:00+08:00
categories: ["Typography"]
tags: ["KaTeX", "Math", "LaTeX"]
description: "展示 YearWeave 本地打包的 KaTeX 渲染引擎对行内公式与独立块级公式的支持效果。"
---

YearWeave 将 KaTeX 脚本与全部字体打包在本地静态目录中，无需访问第三方 CDN，在内网或离线环境下依然能够以极快速度渲染精美公式。

## 行内公式示例

欧拉恒等式 $e^{i\pi} + 1 = 0$ 将自然常数 $e$、虚数单位 $i$、圆周率 $\pi$ 与整数 $0, 1$ 优雅连接；二分查找的时间复杂度为 $O(\log n)$。

如果需要输出字面美元符号而不是公式，只需反斜杠转义，例如价格为 \$19.99。

## 块级公式展示

### 高斯积分

$$
\int_{-\infty}^{+\infty} e^{-x^2}\,dx = \sqrt{\pi}
$$

### Transformer Scaled Dot-Product Attention

$$
\operatorname{Attention}(Q, K, V) = \operatorname{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
$$

### 麦克斯韦方程组（微分形式）

$$
\begin{aligned}
\nabla \cdot \mathbf{E} &= \frac{\rho}{\varepsilon_0} \\
\nabla \cdot \mathbf{B} &= 0 \\
\nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} \\
\nabla \times \mathbf{B} &= \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}
\end{aligned}
$$

## 工程细节

所有 KaTeX 字体在样式表中均使用相对路径 `url(../katex/fonts/...)`，避免在子路径部署或本地预览时产生 404 请求。
