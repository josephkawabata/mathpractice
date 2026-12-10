import numpy as np, sympy as sp
from scipy import stats
from lib import *

# ---------------- Group 5: Testing ----------------
g = 5
num(g, "365 366", r"$\hat\beta=0.8$ with standard error $0.25$. Find the $t$ statistic for $H_0:\beta=0.3$.", (0.8-0.3)/0.25, sol=r"$t=(\hat\beta-\beta_0)/\mathrm{se}$.")

ci = [1.2-1.96*0.4, 1.2+1.96*0.4]
mat(g, "365 366 450", r"$\hat\beta=1.2$ with standard error $0.4$ and a large sample. Give the 95% confidence interval as (lower, upper), using $1.96$. Enter 3 decimals.",
    sp.Matrix([ci]), dp=3, sol=r"$\hat\beta\pm1.96\,\mathrm{se}$.")

RSSr, RSSu, q_, n_, k_ = 120, 100, 2, 53, 5
F = ((RSSr-RSSu)/q_)/(RSSu/(n_-k_))
num(g, "365 366 450", r"A model with $k=5$ parameters is fitted to $n=53$ observations. The unrestricted RSS is $100$. Imposing $q=2$ restrictions raises the RSS to $120$. Find the $F$ statistic to 3 decimals.",
    F, dp=3, sol=r"$F=\dfrac{(RSS_r-RSS_u)/q}{RSS_u/(n-k)}$.")

R2u, R2r = 0.6, 0.5
F2 = ((R2u-R2r)/3)/((1-R2u)/40)

num(g, "365 366 468", r"A two-sided $z$ test gives $z=2.0$. Find the $p$-value to 4 decimals.", 2*(1-stats.norm.cdf(2.0)), dp=4,
    sol=r"$2\,[1-\Phi(2)]$.")

num(g, "366 450 468", r"$\hat\beta=0.5$ with estimated variance $0.04$. Find the Wald statistic for $H_0:\beta=0$.", 0.5**2/0.04,
    sol=r"$W=(\hat\beta-\beta_0)^2/\widehat{\mathrm{Var}}(\hat\beta)$, which is $\chi^2_1$ under $H_0$.")

LR = 2*(-120.3 - (-123.1))
num(g, "366 450 468", r"The maximized log-likelihood is $-120.3$ unrestricted and $-123.1$ with one restriction. Find the $p$-value of the LR test to 4 decimals.", stats.chi2.sf(LR, 1), dp=4,
    sol=r"$LR=2(\ell_u-\ell_r)=5.6\sim\chi^2_1$.")

grp = [np.array([5.0]*4), np.array([7.0]*4), np.array([9.0]*4)]
SSB = 4*((5-7)**2 + 0 + (9-7)**2); SSW = 36
Fa = (SSB/2)/(SSW/9)
num(g, "450", r"One-way ANOVA with 3 groups of 4 observations. The group means are $5,\ 7,\ 9$ and the within-group sum of squares is $36$. Find $F$.", Fa,
    sol=r"$SSB=4(4+0+4)=32$ with $2$ df; $SSW=36$ with $9$ df.")

choice(g, "366 450 468", r"Which test needs only the restricted model to be estimated?",
       "The LM (score) test", ["The Wald test", "The LR test", "All three tests need both models"],
       sol=r"LM evaluates the score of the unrestricted likelihood at the restricted estimate.")

choice(g, "365 366 450", r"What does a $p$-value of $0.03$ mean?",
       r"If $H_0$ were true, a statistic at least this extreme would occur with probability $0.03$",
       [r"$H_0$ is true with probability $0.03$", r"The effect is real with probability $0.97$", r"The estimate is wrong $3\%$ of the time"],
       sol=r"A $p$-value is computed assuming $H_0$.")

# ---------------- Group 6: Matrix regression ----------------
g = 6
X = np.array([[1, 0], [1, 1], [1, 2], [1, 3.]]); yv = np.array([1, 3, 4, 8.])
bh = np.linalg.solve(X.T@X, X.T@yv)
mat(g, "365 366", r"Data: $x=(0,1,2,3)$ and $y=(1,3,4,8)$. Fit $y=\beta_0+\beta_1x+u$ by OLS. Enter $(\hat\beta_0,\ \hat\beta_1)'$ as a column. Decimals are fine.",
    sp.Matrix(bh.reshape(2, 1).tolist()), dp=3, sol=r"$\hat\beta=(X'X)^{-1}X'y$. Slope $=S_{xy}/S_{xx}=11/5$.")
e = yv - X@bh
rss = e@e
num(g, "365 366", r"For the same data ($x=(0,1,2,3)$, $y=(1,3,4,8)$), find $s^2=\mathrm{RSS}/(n-k)$.", rss/2, dp=3, sol=r"RSS $=1.8$ and $n-k=2$.")
s2 = rss/2
sst = np.sum((yv-yv.mean())**2)
num(g, "365 366", r"For the same data find $R^2$ to 4 decimals.", 1-rss/sst, dp=4, sol=r"$R^2=1-RSS/TSS$ with $TSS=26$.")

XtX = sp.Matrix([[4, 6], [6, 14]])
mat(g, "365 366", r"$X'X=\begin{bmatrix}4&6\\6&14\end{bmatrix}$ and $\sigma^2=2$. Find $\mathrm{Var}(\hat\beta\mid X)$. Decimals are fine.", 2*XtX.inv(), dp=3,
    sol=r"$\sigma^2(X'X)^{-1}$ with $\det(X'X)=20$.")

XtXd = sp.diag(1, 4); bu = sp.Matrix([2, 3]); R = sp.Matrix([[1, 1]]); r = sp.Matrix([4])
brl = bu - XtXd.inv()*R.T*(R*XtXd.inv()*R.T).inv()*(R*bu - r)
assert (R*brl - r)[0] == 0
mat(g, "365 366", r"Unrestricted $\hat\beta=(2,3)'$, $X'X=\begin{bmatrix}1&0\\0&4\end{bmatrix}$. Impose $\beta_1+\beta_2=4$ (that is $R=[1\ 1]$, $r=4$). Find the restricted estimate $\hat\beta_R$ as a column. Decimals are fine.",
    brl, dp=3, sol=r"$\hat\beta_R=\hat\beta-(X'X)^{-1}R'[R(X'X)^{-1}R']^{-1}(R\hat\beta-r)$. The result satisfies $R\hat\beta_R=r$.")

xx = np.array([1, 2, 6.]); yy = np.array([1, 2, 9.])
xd, yd = xx-xx.mean(), yy-yy.mean()
num(g, "365 366", r"A regression of $y=(1,2,9)$ on a constant and $x=(1,2,6)$. Use Frisch–Waugh–Lovell: regress demeaned $y$ on demeaned $x$. Find the slope to 4 decimals.",
    (xd@yd)/(xd@xd), dp=4, sol=r"Demeaned $x=(-2,-1,3)$, $y=(-3,-2,5)$; slope $=23/14$.")

xw = np.array([1, 2, 4.]); yw = np.array([3, 5, 10.])
num(g, "366", r"The model is $y_i=\beta x_i+\varepsilon_i$ with $\mathrm{Var}(\varepsilon_i)=\sigma^2x_i^2$. With $x=(1,2,4)$ and $y=(3,5,10)$, find the WLS (GLS) estimate of $\beta$ to 4 decimals.",
    np.mean(yw/xw), dp=4, sol=r"Divide by $x_i$: $y_i/x_i=\beta+\varepsilon_i/x_i$ has constant variance. So $\hat\beta$ is the mean of $y_i/x_i$.")

xr = np.array([1, 2, 3.]); er = np.array([0.5, -1, 0.5])
assert abs(xr@er) < 1e-12
num(g, "365 366 468", r"Regression through the origin with $x=(1,2,3)$ and OLS residuals $e=(0.5,-1,0.5)$. Find the heteroskedasticity-robust (HC0) variance estimate of $\hat\beta$ to 5 decimals.",
    np.sum(xr**2*er**2)/np.sum(xr**2)**2, dp=5, sol=r"$\widehat{\mathrm{Var}}=\dfrac{\sum x_i^2e_i^2}{(\sum x_i^2)^2}=6.5/196$.")

choice(g, "365 366", r"Which assumption is needed for $\hat\beta_{OLS}$ to be unbiased?", r"$E[\varepsilon\mid X]=0$", [r"$\varepsilon$ is normal", r"$\mathrm{Var}(\varepsilon\mid X)$ is constant", r"$\mathrm{Cov}(\varepsilon_i,\varepsilon_j)=0$ for $i\ne j$"],
       sol=r"$E[\hat\beta\mid X]=\beta+(X'X)^{-1}X'E[\varepsilon\mid X]$. Normality and homoskedasticity are not needed for unbiasedness.")

choice(g, "365 366", r"Why does $s^2$ divide the RSS by $n-k$?", r"Because $E[\mathrm{RSS}]=\sigma^2\operatorname{tr}(M)=\sigma^2(n-k)$", [r"Because $n-k$ is always smaller than $n$", r"Because $\hat\beta$ has $k$ unknown entries, so it must be replaced by $k$ variances", r"Because it makes $R^2$ larger"],
       sol=r"$\mathrm{RSS}=\varepsilon'M\varepsilon$, so $E[\mathrm{RSS}]=\sigma^2\operatorname{tr}M$.")


# ---------------- Group 7: IV ----------------
g = 7
num(g, "366", r"$\mathrm{Cov}(z,y)=0.6$ and $\mathrm{Cov}(z,x)=0.2$. Find the simple IV estimate of the slope.", 0.6/0.2, sol=r"$\hat\beta_{IV}=\mathrm{Cov}(z,y)/\mathrm{Cov}(z,x)$.")

num(g, "366", r"A binary instrument $z$. Mean $y$ is $10$ when $z=0$ and $12$ when $z=1$. Mean $x$ is $1$ when $z=0$ and $1.5$ when $z=1$. Find the Wald (IV) estimate.",
    (12-10)/(1.5-1), sol=r"Reduced form difference divided by first stage difference.")

num(g, "366 365", r"The true regressor has variance $4$. It is measured with independent error of variance $1$. If the true slope is $2$, find $\operatorname{plim}\hat\beta_{OLS}$ using the mismeasured regressor.", 2*4/(4+1),
    sol=r"Attenuation factor $\sigma^2_{x^*}/(\sigma^2_{x^*}+\sigma^2_w)=0.8$.")

num(g, "366", r"In $y=\beta x+u$, $\beta=1$, $\mathrm{Cov}(x,u)=0.3$ and $\mathrm{Var}(x)=1.5$. Find $\operatorname{plim}\hat\beta_{OLS}$.", 1+0.3/1.5,
    sol=r"$\operatorname{plim}\hat\beta=\beta+\mathrm{Cov}(x,u)/\mathrm{Var}(x)$.")

num(g, "366", r"A structural equation has 2 endogenous regressors and 1 included exogenous variable. The system has 4 exogenous variables in total. By how many instruments is it overidentified? (Excluded exogenous minus included endogenous.)", (4-1)-2,
    sol=r"Excluded exogenous $=4-1=3$; endogenous regressors $=2$.")

# demand q = 10 - 2p + u ; supply q = 1 + p + v
p_, u_, v_ = sp.symbols("p u v")
sol_ = sp.solve([sp.Eq(10-2*p_+u_, sp.Symbol('q')), sp.Eq(1+p_+v_, sp.Symbol('q'))], [p_, sp.Symbol('q')])
p_red = sp.expand(sol_[p_])
num(g, "366", r"Demand: $q=10-2p+u$. Supply: $q=1+p+v$. $u$ and $v$ have mean $0$. Find the expected equilibrium price $E[p]$ from the reduced form.", p_red.subs({u_: 0, v_: 0}),
    sol=r"Set demand $=$ supply: $p=(9+u-v)/3$.")
cov_pu = sp.Rational(3)/3  # Var(u)=3 -> coefficient of u in p is 1/3
assert sp.diff(p_red, u_) == sp.Rational(1, 3)
num(g, "366", r"Same system, with $\mathrm{Var}(u)=3$ and $u$, $v$ independent. Find $\mathrm{Cov}(p,u)$. A nonzero value is why OLS on the demand equation is inconsistent.", cov_pu,
    sol=r"$p=3+(u-v)/3$, so $\mathrm{Cov}(p,u)=\mathrm{Var}(u)/3$.")

choice(g, "366", r"A valid instrument $z$ for endogenous $x$ must satisfy:", r"$\mathrm{Cov}(z,x)\neq0$ and $\mathrm{Cov}(z,u)=0$", [r"$\mathrm{Cov}(z,x)=0$ and $\mathrm{Cov}(z,u)\neq0$", r"$\mathrm{Cov}(z,x)\neq0$ and $\mathrm{Cov}(z,u)\neq0$", r"$\mathrm{Cov}(z,y)=0$"],
       sol=r"Relevance and exogeneity.")


# ---------------- Group 8: Panel and LDV ----------------
g = 8
yi = np.array([2, 4, 9.])

x1 = np.array([1, 2, 3.]); y1 = np.array([2, 3, 7.]); x2 = np.array([4, 5, 9.]); y2 = np.array([1, 4, 6.])
xd = np.concatenate([x1-x1.mean(), x2-x2.mean()]); ydd = np.concatenate([y1-y1.mean(), y2-y2.mean()])
num(g, "366", r"Two people, three periods each. Person 1: $x=(1,2,3)$, $y=(2,3,7)$. Person 2: $x=(4,5,9)$, $y=(1,4,6)$. Find the fixed-effects slope to 4 decimals.",
    (xd@ydd)/(xd@xd), dp=4, sol=r"Demean within each person, then pool and regress $\ddot y$ on $\ddot x$.")

p = 1/(1+np.exp(-(0.5+0.8*1)))
num(g, "366", r"A logit has $P(y=1\mid x)=\Lambda(0.5+0.8x)$ where $\Lambda(z)=1/(1+e^{-z})$. Find $P(y=1\mid x=1)$ to 4 decimals.", p, dp=4, sol=r"$\Lambda(1.3)$.")

yy = np.array([1, 0, 1]); pp = np.array([0.8, 0.3, 0.6])
num(g, "366", r"Three observations with $y=(1,0,1)$ and fitted probabilities $p=(0.8,0.3,0.6)$. Find the log-likelihood $\sum[y\ln p+(1-y)\ln(1-p)]$ to 4 decimals.",
    np.sum(yy*np.log(pp)+(1-yy)*np.log(1-pp)), dp=4, sol=r"$\ln0.8+\ln0.7+\ln0.6$.")

num(g, "366", r"Logit coefficient on $x$ is $0.8$ and the fitted probability is $p=0.7858$ at the point of interest. Find the marginal effect $\beta\,p(1-p)$ to 4 decimals.", 0.8*0.7858*(1-0.7858), dp=4,
    sol=r"For a logit, $\partial P/\partial x=\beta\,\Lambda(z)(1-\Lambda(z))$.")

num(g, "366", r"A probit has index $x'\beta=0.4$ and coefficient $\beta_x=0.5$. Find the marginal effect $\phi(x'\beta)\,\beta_x$ to 4 decimals.", stats.norm.pdf(0.4)*0.5, dp=4,
    sol=r"$\partial P/\partial x=\phi(x'\beta)\beta_x$.")


choice(g, "366", r"A key limit of the linear probability model is:", "Fitted probabilities can lie outside $[0,1]$, and the errors are heteroskedastic by construction",
       ["It cannot be estimated by OLS", "It always has $R^2=1$", "It needs normal errors"], sol=r"$\mathrm{Var}(u\mid x)=p(x)(1-p(x))$ varies with $x$.")

num(g, "366", r"Ridge in one variable: minimize $\sum(y-\beta x)^2+\lambda\beta^2$. With $\sum x^2=10$, $\sum xy=15$ and $\lambda=5$, find $\hat\beta_{ridge}$.", 15/(10+5),
    sol=r"$\hat\beta=\dfrac{\sum xy}{\sum x^2+\lambda}$.")

choice(g, "366", r"Which is the lasso objective?", r"$\sum(y_i-x_i'\beta)^2+\lambda\sum_j|\beta_j|$", [r"$\sum(y_i-x_i'\beta)^2+\lambda\sum_j\beta_j^2$", r"$\sum|y_i-x_i'\beta|+\lambda\sum_j\beta_j^2$", r"$\sum(y_i-x_i'\beta)^2-\lambda\sum_j|\beta_j|$"],
       sol=r"Lasso uses an $\ell_1$ penalty. Ridge uses $\ell_2$.")

choice(g, "366", r"Why can the fixed-effects estimator not estimate the coefficient of a time-invariant regressor?", r"The within transformation turns it into zero", ["It is perfectly correlated with the error", "It has too few degrees of freedom", "FE always drops the last regressor"],
       sol=r"$z_i-\bar z_i=0$.")
