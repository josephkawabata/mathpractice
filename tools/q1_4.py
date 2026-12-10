import numpy as np, sympy as sp
from scipy import stats
from lib import *

x, y, t, n, S, lam, b = sp.symbols("x y t n S lam b", positive=True)

# ---------------- Group 1: Calculus ----------------
g = 1
f = x**2 * sp.log(x)
expr(g, "365 366 450 348", r"Find $\dfrac{d}{dx}\big[x^2\ln x\big]$.", sp.diff(f, x), ["x"],
     sol=r"Product rule: $2x\ln x + x^2\cdot\frac1x$.")

f = 2*x + 1/x
val = sp.integrate(f, (x, 1, sp.E))
num(g, "348 450", r"Evaluate $\displaystyle\int_1^{e}\left(2x+\frac1x\right)dx$. Give an exact value or 3 decimals.", val, dp=3,
    sol=r"Antiderivative $x^2+\ln x$, evaluated from $1$ to $e$.")

expr(g, "468 457 348 450", r"Write the second order Taylor expansion of $\ln(1+x)$ around $x=0$ as a polynomial in $x$.",
     sp.series(sp.log(1+x), x, 0, 3).removeO(), ["x"], dom=(-0.9, 1.5),
     sol=r"$f(0)=0$, $f'(0)=1$, $f''(0)=-1$.")

h = sp.Rational(1, 5)
sq = sp.sqrt(x)
T2 = sq.subs(x, 4) + sp.diff(sq, x).subs(x, 4)*h + sp.diff(sq, x, 2).subs(x, 4)*h**2/2

X1, Y1 = sp.symbols("x1 y1")
F = X1**2*Y1 + sp.exp(X1*Y1)
gr = sp.Matrix([sp.diff(F, X1), sp.diff(F, Y1)]).subs({X1: 1, Y1: 1})
mat(g, "366 365 348", r"Let $f(x,y)=x^2y+e^{xy}$. Find the gradient $\nabla f(1,1)$ as a column vector. Entries may use $e$, for example <code>2+e</code>.",
    gr, dp=4, sol=r"$f_x=2xy+ye^{xy}$, $f_y=x^2+xe^{xy}$.")

H = sp.hessian(F, (X1, Y1)).subs({X1: 1, Y1: 0})
mat(g, "366 348", r"For the same $f(x,y)=x^2y+e^{xy}$, find the Hessian at $(1,0)$.", H,
    sol=r"$f_{xx}=2y+y^2e^{xy}$, $f_{xy}=2x+e^{xy}+xye^{xy}$, $f_{yy}=x^2e^{xy}$.")

xs, ys = np.array([1., 2., 3.]), np.array([2., 3., 7.])
grad = -2*np.sum(xs*(ys-1.0*xs))
num(g, "365 366", r"Let $S(b)=\sum_{i=1}^{3}(y_i-bx_i)^2$ with $x=(1,2,3)$ and $y=(2,3,7)$. Find $S'(1)$.", int(grad),
    sol=r"$S'(b)=-2\sum x_i(y_i-bx_i)$. This is the one-parameter version of $-2X'(y-X\beta)$.")

mu, var = 4, sp.Rational(1, 4)
gp = sp.diff(sp.sqrt(x), x).subs(x, mu)
num(g, "365 366 450", r"An estimator has mean $4$ and variance $0.25$. Use the delta method to approximate $\mathrm{Var}(\sqrt{\hat\theta})$. Give 5 decimals.",
    gp**2*var, dp=5, sol=r"$\mathrm{Var}(g(\hat\theta))\approx g'(\theta)^2\,\mathrm{Var}(\hat\theta)$ with $g'(4)=\frac14$.")

res = 100*(float(np.exp(0.08))-1)
num(g, "365 366", r"In $\ln(\text{wage})=1.5+0.08\,\text{educ}+u$, one more year of education changes the wage by exactly what percent? Give 2 decimals.",
    res, dp=2, sol=r"Exact change: $100(e^{0.08}-1)$. The approximation $100\times0.08$ is close but not exact.")

res = 100*(1.1**-1.2 - 1)


num(g, "450 365", r"Evaluate $\displaystyle\int_0^\infty x e^{-2x}\,dx$.", sp.integrate(x*sp.exp(-2*x), (x, 0, sp.oo)), dp=None,
    sol=r"One integration by parts: $\int_0^\infty x e^{-\lambda x}dx=1/\lambda^2$.")

# ---------------- Group 2: Linear algebra ----------------
g = 2
A = sp.Matrix([[2, 1], [1, 3]]); B = sp.Matrix([[1, 0], [2, 1]])

A = sp.Matrix([[4, 3], [2, 2]])
mat(g, "348 365 366", r"Find $A^{-1}$ for $A=\begin{bmatrix}4&3\\2&2\end{bmatrix}$. Fractions like <code>-3/2</code> are fine.", A.inv(),
    sol=r"$\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$ with $\det A=2$.")

A = sp.Matrix([[2, 0, 1], [1, 3, 2], [0, 1, 4]])

num(g, "365 366", r"A regression has $n=50$ observations and $k=4$ regressors (including the constant). Find $\operatorname{tr}(M)$ where $M=I-X(X'X)^{-1}X'$.",
    50-4, sol=r"$\operatorname{tr}(P)=k$ so $\operatorname{tr}(M)=n-k$.")

Xv = sp.Matrix([1, 2])
P = Xv*(Xv.T*Xv).inv()*Xv.T
mat(g, "365 366", r"Let $X=\begin{bmatrix}1\\2\end{bmatrix}$ (one regressor, $n=2$). Find $P=X(X'X)^{-1}X'$. Fractions are fine.", P,
    sol=r"$X'X=5$, so $P=\frac15XX'$.")

A = sp.Matrix([[2, 1], [1, 3]]); xv = sp.Matrix([1, 2])
mat(g, "365 366 450", r"Let $A=\begin{bmatrix}2&1\\1&3\end{bmatrix}$. Find the gradient $\dfrac{\partial\,(x'Ax)}{\partial x}$ at $x=(1,2)'$ as a column vector.", (A+A.T)*xv,
    sol=r"$\partial(x'Ax)/\partial x=(A+A')x=2Ax$ for symmetric $A$.")

XtX = sp.Matrix([[5, 2], [2, 2]]); lam_r = sp.Rational(1, 2)
ev = sorted((XtX + lam_r*sp.eye(2)).eigenvals().keys(), key=lambda v: float(v))
mat(g, "366 365", r"For $X'X=\begin{bmatrix}5&2\\2&2\end{bmatrix}$ and ridge parameter $\lambda=0.5$, find the two eigenvalues of $X'X+\lambda I$. Enter them in increasing order.",
    sp.Matrix([ev]), sol=r"Eigenvalues of $X'X$ are $1$ and $6$. Adding $\lambda I$ adds $\lambda$ to each.")

C = sp.Matrix([[sp.Rational(1, 2), sp.Rational(3, 10)], [1, 0]])
big = max(C.eigenvals().keys(), key=lambda v: float(v))
num(g, "468 457", r"The AR(2) model $y_t=0.5y_{t-1}+0.3y_{t-2}+\varepsilon_t$ has companion matrix $\begin{bmatrix}0.5&0.3\\1&0\end{bmatrix}$. Find its larger eigenvalue to 4 decimals.",
    big, dp=4, sol=r"$\lambda^2-0.5\lambda-0.3=0$.")

K = sp.kronecker_product(sp.Matrix([[1, 2], [0, 1]]), sp.Matrix([[1], [2]]))
mat(g, "366", r"Find the Kronecker product $A\otimes b$ for $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$ and $b=\begin{bmatrix}1\\2\end{bmatrix}$ (a $4\times2$ matrix).", K,
    sol=r"Each entry $a_{ij}$ is replaced by the block $a_{ij}b$.")

choice(g, "365 366", r"A symmetric idempotent matrix $M$ (such as a projection matrix) has which possible eigenvalues?",
       r"Only $0$ and $1$", [r"Only $1$", r"Any value in $[-1,1]$", r"Only $0$ and $-1$"],
       sol=r"If $Mv=\lambda v$ then $\lambda v=M^2v=\lambda^2v$, so $\lambda\in\{0,1\}$.")

choice(g, "366 365", r"For which $c$ is $\begin{bmatrix}2&c\\c&2\end{bmatrix}$ positive definite?",
       r"$|c|<2$", [r"$c>0$", r"$|c|<4$", r"$c<2$"], sol=r"Positive definite needs $2>0$ and $\det=4-c^2>0$.")

# ---------------- Group 3: Probability ----------------
g = 3
num(g, "365 366 450", r"$\mathrm{Var}(X)=4$, $\mathrm{Var}(Y)=9$ and $\mathrm{Cov}(X,Y)=1$. Find $\mathrm{Var}(2X-3Y)$.", 4*4 + 9*9 - 2*2*3*1,
    sol=r"$a^2\mathrm{Var}X+b^2\mathrm{Var}Y+2ab\,\mathrm{Cov}$ with $a=2$, $b=-3$.")

num(g, "365 366 450", r"$X$ and $Y$ have $\mathrm{Var}(X)=1$, $\mathrm{Var}(Y)=4$ and $\mathrm{Cov}(X,Y)=0.5$. Find $\mathrm{Cov}(X+Y,\,X-Y)$.", 1 - 4,
    sol=r"$\mathrm{Var}X-\mathrm{Var}Y$; the cross terms cancel.")

num(g, "365 366 450", r"$E[Y\mid X]=2+3X$ and $E[X]=1$. Find $E[Y]$.", 2 + 3*1, sol=r"Law of iterated expectations.")

num(g, "365 366 450", r"$E[Y\mid X]=2+3X$, $\mathrm{Var}(Y\mid X)=4$ and $\mathrm{Var}(X)=2$. Find $\mathrm{Var}(Y)$.", 4 + 9*2,
    sol=r"$\mathrm{Var}(Y)=E[\mathrm{Var}(Y\mid X)]+\mathrm{Var}(E[Y\mid X])=4+9\cdot2$.")

num(g, "468 457", r"If $\ln X\sim N(0.1,\,0.04)$ (variance $0.04$), find $E[X]$ to 4 decimals.", np.exp(0.1 + 0.04/2), dp=4,
    sol=r"$E[X]=\exp(\mu+\sigma^2/2)$.")

num(g, "365 450", r"$Z_1,\dots,Z_5$ are iid $N(0,1)$. Find $\mathrm{Var}\left(\sum_{i=1}^5Z_i^2\right)$.", 2*5,
    sol=r"The sum is $\chi^2_5$ and $\mathrm{Var}(\chi^2_k)=2k$.")

p = 1 - stats.norm.cdf((10.4-10)/(2/np.sqrt(100)))
num(g, "365 450 366", r"$X_1,\dots,X_{100}$ are iid with mean $10$ and standard deviation $2$. Use the CLT to approximate $P(\bar X>10.4)$. Give 4 decimals.", p, dp=4,
    sol=r"$\bar X\approx N(10,\,0.2^2)$, so $z=2$.")

p = stats.norm.cdf(1) - stats.norm.cdf(-1)
num(g, "450 365", r"$X\sim N(5,\,4)$ (variance $4$). Find $P(3<X<7)$ to 4 decimals.", p, dp=4, sol=r"That is $P(|Z|<1)$.")

choice(g, "365 366 450", r"Which statement about $F$ and $t$ distributions is correct?",
       r"If $T\sim t_n$ then $T^2\sim F_{1,n}$", [r"If $T\sim t_n$ then $T^2\sim\chi^2_n$", r"$F_{1,n}$ is the square root of $t_n$", r"$t_n$ has thinner tails than $N(0,1)$"],
       sol=r"$T=Z/\sqrt{V/n}$, so $T^2=Z^2/(V/n)=\chi^2_1/(\chi^2_n/n)$.")

# ---------------- Group 4: Estimation ----------------
g = 4
expr(g, "365 450", r"$y_1,\dots,y_n$ are iid exponential with density $\lambda e^{-\lambda y}$. Let $S=\sum y_i$. Find the MLE $\hat\lambda$ in terms of $n$ and $S$.",
     n/S, ["n", "S"], dom=(1, 5), sol=r"$\ell=n\ln\lambda-\lambda S$, $\ell'=n/\lambda-S=0$.")

num(g, "450", r"$y_1,\dots,y_n$ are iid $N(0,\sigma^2)$ with known mean $0$. With $n=10$ and $\sum y_i^2=35$, find the MLE of $\sigma^2$.", sp.Rational(35, 10),
    sol=r"$\hat\sigma^2=\frac1n\sum y_i^2$.")

p0 = sp.Rational(1, 5); nn = 50
num(g, "450 365", r"One Bernoulli($p$) observation has Fisher information $I(p)=\dfrac{1}{p(1-p)}$. For $n=50$ observations at $p=0.2$, find the total information $nI(p)$.",
    nn/(p0*(1-p0)), sol=r"$50/(0.2\times0.8)$.")

num(g, "450 365", r"For the same setup ($n=50$, $p=0.2$), find the asymptotic variance of $\hat p$.", p0*(1-p0)/nn, dp=4,
    sol=r"$\mathrm{Var}(\hat p)\approx[nI(p)]^{-1}=p(1-p)/n$.")

data = np.array([2, 4, 3, 5, 1])

n_, s2 = 10, 4
bias = -s2/n_
var_mle = 2*(n_-1)*s2**2/n_**2
mse = var_mle + bias**2
num(g, "450 365", r"$y_i$ iid $N(\mu,\sigma^2)$ with $\sigma^2=4$ and $n=10$. The MLE $\hat\sigma^2=\frac1n\sum(y_i-\bar y)^2$ has $\mathrm{Var}(\hat\sigma^2)=\dfrac{2(n-1)\sigma^4}{n^2}$. Find its MSE.", mse, dp=4,
    sol=r"Bias is $-\sigma^2/n=-0.4$. MSE $=\mathrm{Var}+\mathrm{bias}^2=2.88+0.16$.")

alpha_hat = 6**2/12; beta_hat = 6/12
mat(g, "450", r"Method of moments for Gamma($\alpha$, rate $\beta$), where $E[Y]=\alpha/\beta$ and $\mathrm{Var}(Y)=\alpha/\beta^2$. The sample mean is $6$ and the sample variance is $12$. Enter $(\hat\alpha,\ \hat\beta)$.",
    sp.Matrix([[alpha_hat, beta_hat]]), sol=r"$\beta=\text{mean}/\text{var}$, $\alpha=\text{mean}^2/\text{var}$.")

lam0, n0 = 2, 25
num(g, "450 365", r"$\hat\lambda$ is the exponential MLE with $\mathrm{Var}(\hat\lambda)\approx\lambda^2/n$. Use the delta method to find the approximate variance of $1/\hat\lambda$ when $\lambda=2$ and $n=25$.",
    sp.Rational(1, 1)/(n0*lam0**2), dp=4, sol=r"$g(\lambda)=1/\lambda$, $g'^2=\lambda^{-4}$; so $\lambda^{-4}\cdot\lambda^2/n=1/(n\lambda^2)$.")

num(g, "450", r"The MLE of $\sigma^2$ is $3.5$. What is the MLE of $\sigma$? Give 4 decimals.", np.sqrt(3.5), dp=4, sol=r"Invariance of the MLE.")

choice(g, "450 366", r"Which statement about the MLE under standard regularity conditions is correct?",
       r"It is asymptotically normal with variance equal to the inverse Fisher information", [r"It is always unbiased in finite samples", r"Its variance is always smaller than any other estimator's", r"It needs the data to be normal"],
       sol=r"Asymptotic normality and efficiency are large-sample results.")
