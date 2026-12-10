import numpy as np, sympy as sp
from lib import *

# ---------------- Group 9: Time series ----------------
g = 9
num(g, "468 457", r"A price rises from $100$ to $105$. Find the log return $\ln(P_1/P_0)$ to 5 decimals.", np.log(1.05), dp=5, sol=r"Simple return is $5\%$. The log return is slightly smaller.")

num(g, "457 468", r"A stationary AR(1) $y_t=0.6\,y_{t-1}+\varepsilon_t$. Find the autocorrelation $\rho(3)$.", 0.6**3, dp=4, sol=r"$\rho(h)=\phi^h$.")


num(g, "457 468", r"MA(1): $y_t=\varepsilon_t+0.5\,\varepsilon_{t-1}$. Find $\rho(1)$.", 0.5/(1+0.5**2), dp=4, sol=r"$\rho(1)=\theta/(1+\theta^2)$ and $\rho(h)=0$ for $h\ge2$.")

choice(g, "457 468", r"Which AR(2) model $y_t=\phi_1y_{t-1}+\phi_2y_{t-2}+\varepsilon_t$ is stationary?",
       r"$\phi_1=0.5,\ \phi_2=0.3$", [r"$\phi_1=0.7,\ \phi_2=0.4$", r"$\phi_1=1,\ \phi_2=0$", r"$\phi_1=-0.5,\ \phi_2=-1.2$"],
       sol=r"Stationarity: $\phi_1+\phi_2<1$, $\phi_2-\phi_1<1$ and $|\phi_2|<1$.")

num(g, "468 457", r"A random walk $y_t=y_{t-1}+\varepsilon_t$ with $y_0=0$ and $\mathrm{Var}(\varepsilon_t)=0.04$. Find $\mathrm{Var}(y_{25})$.", 25*0.04,
    sol=r"$\mathrm{Var}(y_t)=t\sigma^2$. It grows without bound.")

phi, c, yT = 0.6, 2, 6
y1 = c + phi*yT; y2 = c + phi*y1
num(g, "457 468", r"$y_t=2+0.6\,y_{t-1}+\varepsilon_t$ and $y_T=6$. Find the 2-step-ahead forecast $\hat y_{T+2|T}$ to 4 decimals.", y2, dp=4,
    sol=r"$\hat y_{T+1}=5.6$, $\hat y_{T+2}=2+0.6(5.6)$. The long-run mean is $c/(1-\phi)=5$.")

num(g, "468 457", r"GARCH(1,1): $\sigma^2_{t+1}=\omega+\alpha\varepsilon_t^2+\beta\sigma_t^2$ with $\omega=0.1$, $\alpha=0.1$, $\beta=0.8$, $\varepsilon_t=2$ and $\sigma^2_t=1.5$. Find $\sigma^2_{t+1}$.",
    0.1+0.1*4+0.8*1.5, dp=4, sol=r"$0.1+0.1(4)+0.8(1.5)$.")

num(g, "468", r"For the same GARCH(1,1) ($\omega=0.1$, $\alpha=0.1$, $\beta=0.8$), find the unconditional variance $\omega/(1-\alpha-\beta)$.", 0.1/(1-0.1-0.8), dp=4,
    sol=r"Needs $\alpha+\beta<1$.")

num(g, "468", r"Stationary returns have first-order autocorrelation $\rho_1=0.15$ and negligible higher-order autocorrelation. Find the variance ratio $VR(2)=\mathrm{Var}(r_t+r_{t-1})/(2\mathrm{Var}(r_t))$.", 1+0.15, dp=4,
    sol=r"$VR(2)=1+\rho_1$. $VR=1$ under a random walk.")

choice(g, "468 457", r"A series is difference-stationary (has a unit root). A one-time shock $\varepsilon_t$ has what long-run effect on $y$?", "The effect is permanent", ["The effect dies out geometrically", "The effect doubles each period", "The effect is zero because the mean is fixed"],
       sol=r"$y_t=y_0+\sum\varepsilon_s$ so shocks accumulate. A trend-stationary series returns to its trend.")

choice(g, "468", r"Two series $x_t,y_t$ are both $I(1)$. They are cointegrated if:", r"some linear combination $y_t-\beta x_t$ is $I(0)$", [r"$y_t-\beta x_t$ is $I(1)$ for every $\beta$", r"both are stationary", r"their first differences are correlated"],
       sol=r"They share a common stochastic trend, so a combination is stationary.")

# ---------------- Group 10: Numerical methods ----------------
g = 10
tru = np.pi; ap = 22/7

num(g, "348", r"A method has truncation error $O(h^2)$. The error is $0.08$ with $h=0.2$. Predict the error with $h=0.1$.", 0.08/4, dp=4, sol=r"Halving $h$ divides an $O(h^2)$ error by $4$.")

num(g, "348", r"How many bisection steps are needed to shrink an interval of length $1$ to length below $10^{-3}$?", int(np.ceil(np.log2(1000))),
    sol=r"Need $2^{-n}<10^{-3}$, so $n\ge\log_2 1000\approx9.97$.")

xn = sp.Rational(3, 2); fx = lambda z: z**2-2
newton = xn - fx(xn)/(2*xn)
num(g, "348", r"One Newton step for $f(x)=x^2-2$ from $x_0=1.5$. Find $x_1$ to 5 decimals.", newton, dp=5, sol=r"$x_1=x_0-f(x_0)/f'(x_0)=1.5-0.25/3$.")

x0_, x1_ = 1, 2
sec = x1_ - fx(x1_)*(x1_-x0_)/(fx(x1_)-fx(x0_))
num(g, "348", r"One secant step for $f(x)=x^2-2$ with $x_0=1$ and $x_1=2$. Find $x_2$ to 4 decimals.", sp.Rational(sec), dp=4, sol=r"$x_2=x_1-f(x_1)\dfrac{x_1-x_0}{f(x_1)-f(x_0)}$.")

A = sp.Matrix([[2, 1, 1], [4, 3, 3], [8, 7, 9]])
L, U, _ = A.LUdecomposition()
mat(g, "348 365", r"Find the unit lower triangular $L$ in the LU factorization (no pivoting) of $A=\begin{bmatrix}2&1&1\\4&3&3\\8&7&9\end{bmatrix}$.", L, sol=r"Multipliers: $l_{21}=2$, $l_{31}=4$, and then $l_{32}=3$.")
Asys = sp.Matrix([[1, 1, 1], [2, 3, -1], [4, 5, 3]]); bb = Asys*sp.Matrix([1, 2, -1])
xsol = Asys.LUsolve(bb); assert Asys*xsol == bb
mat(g, "348", r"Solve $\begin{bmatrix}1&1&1\\2&3&-1\\4&5&3\end{bmatrix}x=\begin{bmatrix}2\\9\\11\end{bmatrix}$ by Gaussian elimination. Enter $x$ as a column.", xsol, dp=4, sol=r"Eliminate below the pivots, then back-substitute.")

pts = [(0, 1), (1, 3), (2, 11)]
xs_ = sp.symbols("x")
poly = sp.interpolate(pts, xs_)
expr(g, "348", r"Find the quadratic that passes through $(0,1)$, $(1,3)$ and $(2,11)$.", poly, ["x"], dom=(-2, 3), sol=r"Newton form: $1+2x+3x(x-1)$.")

pts = np.array([[0, 1], [1, 2], [2, 2.]])
Xd = np.c_[np.ones(3), pts[:, 0]]
coef = np.linalg.lstsq(Xd, pts[:, 1], rcond=None)[0]
mat(g, "348 365", r"Fit a line $y=a+bx$ by least squares to $(0,1)$, $(1,2)$, $(2,2)$. Enter $(a,\ b)$ as a row. Decimals are fine.", sp.Matrix([coef.tolist()]), dp=4,
    sol=r"Normal equations $X'X\beta=X'y$.")

fn = lambda z: 4/(1+z**2)
xsn = np.linspace(0, 1, 5); h = 0.25
trap = h*(fn(xsn[0])/2 + fn(xsn[1:-1]).sum() + fn(xsn[-1])/2)
simp = h/3*(fn(xsn[0]) + 4*fn(xsn[1]) + 2*fn(xsn[2]) + 4*fn(xsn[3]) + fn(xsn[4]))
num(g, "348", r"Trapezoid rule with $n=4$ subintervals for $\int_0^1\frac{4}{1+x^2}dx$. Give 5 decimals.", trap, dp=5, sol=r"$\frac h2[f_0+2f_1+2f_2+2f_3+f_4]$ with $h=0.25$.")
num(g, "348", r"Simpson's rule with $n=4$ subintervals for $\int_0^1\frac{4}{1+x^2}dx$. Give 5 decimals.", simp, dp=5, sol=r"$\frac h3[f_0+4f_1+2f_2+4f_3+f_4]$.")

yE = 2.0; tE = 0.0; hE = 0.5
for _ in range(2):
    yE += hE*(yE - tE); tE += hE
num(g, "348", r"Euler's method for $y'=y-t$, $y(0)=2$ with $h=0.5$. Find $y(1)$ (two steps).", yE, dp=4, sol=r"$y_1=2+0.5(2)=3$, $y_2=3+0.5(3-0.5)$.")

hh = 0.1
k1 = 1; k2 = 1+hh/2*k1; k3 = 1+hh/2*k2; k4 = 1+hh*k3
rk = 1 + hh/6*(k1+2*k2+2*k3+k4)
num(g, "348", r"One RK4 step for $y'=y$, $y(0)=1$ with $h=0.1$. Find $y_1$ to 6 decimals.", rk, dp=6, sol=r"$k_1=1,\ k_2=1.05,\ k_3=1.0525,\ k_4=1.10525$; $y_1=1+\frac{0.1}{6}(k_1+2k_2+2k_3+k_4)$.")


choice(g, "348", r"For large $x$, computing $\sqrt{x+1}-\sqrt{x}$ directly loses accuracy because of cancellation. Which formula avoids this?", r"$\dfrac{1}{\sqrt{x+1}+\sqrt{x}}$", [r"$\sqrt{x+1}\cdot\sqrt{x}$", r"$\dfrac{1}{\sqrt{x+1}-\sqrt{x}}$", r"$(\sqrt{x+1}-\sqrt{x})^2$"],
       sol=r"Multiply by the conjugate. This is round-off error from subtracting nearly equal numbers.")

# ---------------- Group 11: Optimization ----------------
g = 11
xx_ = sp.symbols("x")
f = xx_**2 - 4*xx_ + 7
xstar = sp.solve(sp.diff(f, xx_), xx_)[0]
num(g, "365 366 348", r"Minimize $f(x)=x^2-4x+7$. Find the minimizing $x$.", xstar, sol=r"$f'(x)=2x-4=0$ and $f''=2>0$.")

a_, b_ = sp.symbols("a b")
F2 = a_**2 + a_*b_ + b_**2 - 3*a_
st = sp.solve([sp.diff(F2, a_), sp.diff(F2, b_)], [a_, b_])
mat(g, "366 365", r"Find the stationary point $(x,y)$ of $f(x,y)=x^2+xy+y^2-3x$ and enter it as a row.", sp.Matrix([[st[a_], st[b_]]]), sol=r"$2x+y=3$ and $x+2y=0$. Hessian $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ is positive definite, so it is a minimum.")

choice(g, "366 365", r"The function $f(x,y)=x^2+4xy+y^2$ has a stationary point at the origin. It is:", "a saddle point", ["a minimum", "a maximum", "an inflection point in one variable only"],
       sol=r"Hessian $\begin{bmatrix}2&4\\4&2\end{bmatrix}$ has eigenvalues $6$ and $-2$.")

fN = sp.exp(xx_) - 2*xx_
x1N = 1 - sp.diff(fN, xx_).subs(xx_, 1)/sp.diff(fN, xx_, 2).subs(xx_, 1)
num(g, "348 366", r"Newton's method for minimizing $f(x)=e^x-2x$, starting at $x_0=1$. Find $x_1$ to 5 decimals.", x1N, dp=5, sol=r"$x_1=x_0-f'(x_0)/f''(x_0)=1-(e-2)/e$. The true minimizer is $\ln2\approx0.693$.")

a, b2 = sp.symbols("a b2")
F4 = a**4/4 + b2**2
grd = sp.Matrix([sp.diff(F4, a), sp.diff(F4, b2)]).subs({a: 2, b2: 1})
Hh = sp.hessian(F4, (a, b2)).subs({a: 2, b2: 1})
step = sp.Matrix([2, 1]) - Hh.inv()*grd
mat(g, "348 366", r"One Newton step for minimizing $f(x,y)=\tfrac14x^4+y^2$ from $(2,1)'$. Enter the new point as a column. Decimals are fine.", step, dp=4,
    sol=r"$x_1=x_0-H^{-1}\nabla f$ with $\nabla f=(8,2)'$, $H=\mathrm{diag}(12,2)$.")

xs, ys = np.array([1., 2., 3.]), np.array([2., 3., 7.])
num(g, "365 366", r"Minimize $S(b)=\sum(y_i-bx_i)^2$ for $x=(1,2,3)$ and $y=(2,3,7)$. Find the minimizer $\hat b$ to 4 decimals.", (xs@ys)/(xs@xs), dp=4,
    sol=r"$S'=-2\sum x(y-bx)=0$ and $S''=2\sum x^2>0$.")

nn, kk = 10, 3
ph = kk/nn
d2 = -(kk/ph**2 + (nn-kk)/(1-ph)**2)
num(g, "450 366", r"Bernoulli log-likelihood $\ell(p)=k\ln p+(n-k)\ln(1-p)$ with $n=10$ and $k=3$. Find $\ell''(\hat p)$ at the MLE, to 3 decimals.", d2, dp=3,
    sol=r"$\ell''=-k/p^2-(n-k)/(1-p)^2$ at $\hat p=0.3$. The negative sign confirms a maximum.")

choice(g, "366", r"The ridge objective is $\|y-X\beta\|^2+\lambda\|\beta\|^2$ with $\lambda>0$. Its Hessian $2(X'X+\lambda I)$ is:", "positive definite, so the stationary point is the unique minimizer", ["only positive semidefinite", "indefinite", "negative definite"],
       sol=r"$X'X$ is positive semidefinite and $\lambda I$ is positive definite.")
