# 数学公式渲染冒烟测试

> 本文件用于验证 KaTeX 渲染管线是否正常工作。

---

## 行内公式

中文正文中的行内公式：质能方程 $E=mc^2$。布尔代数：$Y = AB + A'C$。D触发器特性方程 $Q^* = D$。

## 独立公式

分数：
$$\frac{a+b}{c+d}$$

根式：
$$\sqrt{a^2 + b^2}$$

求和：
$$\sum_{i=1}^{n} i$$

极限：
$$\lim_{n \to \infty} \frac{1}{n}$$

## 积分

一重积分：$$\int_a^b f(x)\,dx$$

二重积分：$$\iint_D f(x,y)\,dx\,dy$$

三重积分：$$\iiint_\Omega f(x,y,z)\,dx\,dy\,dz$$

## 矩阵与行列式

矩阵：
$$\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$$

行列式：
$$\begin{vmatrix} a & b \\ c & d \end{vmatrix}$$

## 分段函数与多行推导

cases：
$$f(x)=\begin{cases} x^2, & x \ge 0, \\ -x, & x < 0. \end{cases}$$

aligned：
$$\begin{aligned} A+B &= B+A, \\ A(B+C) &= AB+AC. \end{aligned}$$

## 向量与逻辑

向量：$\vec{a} \cdot \vec{b} = |\vec{a}||\vec{b}|\cos\theta$

逻辑取反：$Q^* = J\overline{Q} + \overline{K}Q$

## 表格中的公式

| 表达式 | 名称 |
|--------|------|
| $Y = A \oplus B = AB' + A'B$ | 异或 |
| $Q^* = JQ' + K'Q$ | JK触发器 |
| $S = A \oplus B \oplus CI$ | 全加器和 |

## 混排

中文 $x^2+y^2=z^2$ 英文 $f(x)=ax^2+bx+c$ 和 Emoji ⭐ 正常。
