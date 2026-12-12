import sympy as sp
from lib import *

# Every course needs this group, so each exercise is tagged with all of them.
ALL = "348 365 366 468 457 450"
g = 0

# Fractions, with order of operations (powers and products before sums).
val = sp.Rational(2, 3) + sp.Rational(3, 4) * sp.Rational(2, 5) - sp.Rational(1, 2)**2
num(g, ALL, r"Evaluate $\dfrac{2}{3}+\dfrac{3}{4}\times\dfrac{2}{5}-\left(\dfrac{1}{2}\right)^{2}$, using the usual order of operations. A fraction is fine.",
    val, sol=r"Powers and products come first: $\left(\frac12\right)^2=\frac14$ and $\frac34\cdot\frac25=\frac{3}{10}$. Then $\frac23+\frac{3}{10}-\frac14=\frac{43}{60}$.")

# Percent change. A rise of 10% and a fall of 10% do not cancel.
start = 4000
final = start * sp.Rational(11, 10) * sp.Rational(9, 10)
pct = (final - start) / start * 100
num(g, ALL, r"A salary of $4000$ rises by $10\%$ and then falls by $10\%$. What is the percent change from the original salary? Enter a negative number if it fell.",
    pct, sol=r"After the rise the salary is $4000\times 1.1=4400$. After the fall it is $4400\times 0.9=3960$. The percent change is $100(3960-4000)/4000=-1$. Equal percent moves up and down do not cancel.")

# Exponent rules and roots.
x = sp.symbols("x", positive=True)
simplified = sp.simplify(sp.sqrt(48) * x**5 / (sp.sqrt(3) * x**2))
expr(g, ALL, r"Simplify $\dfrac{\sqrt{48}\,x^{5}}{\sqrt{3}\,x^{2}}$ for $x>0$. Enter an expression in $x$.",
     simplified, ["x"],
     sol=r"$\sqrt{48}/\sqrt{3}=\sqrt{16}=4$ and $x^{5}/x^{2}=x^{3}$, so the product is $4x^{3}$.")

# Logarithm rules, then exponentiate to finish the equation.
log_eq = sp.log(2 * x) - sp.log(5) - sp.log(3)
root = sp.solve(log_eq, x)[0]
num(g, ALL, r"Solve $\ln(2x)-\ln(5)=\ln(3)$. Enter $x$. A fraction is fine.",
    root, sol=r"The difference rule gives $\ln(2x/5)=\ln 3$, so $2x/5=3$ and $x=15/2$. Exponentiating both sides is the same step. The solution is positive, so both logarithms are defined.")

# Quadratic formula. Also factors as (2x+1)(x-3).
u = sp.symbols("u")
roots = sorted(sp.solve(2 * u**2 - 5 * u - 3, u), key=float)
mat(g, ALL, r"Solve $2x^{2}-5x-3=0$. Enter the roots in increasing order as a row of two numbers. Fractions are fine.",
    sp.Matrix([[roots[0], roots[1]]]),
    sol=r"The discriminant is $25+24=49$, so $x=(5\pm 7)/4$. The roots are $-\frac12$ and $3$. It also factors as $(2x+1)(x-3)$.")

# Two-equation linear system.
y = sp.symbols("y")
sol = sp.solve([2 * x + 3 * y - 1, x - y - 2], [x, y])
mat(g, ALL, r"Solve $2x+3y=1$ and $x-y=2$. Enter $(x,y)$ as a column vector. Fractions are fine.",
    sp.Matrix([sol[x], sol[y]]),
    sol=r"From the second equation, $x=y+2$. Substitute: $2(y+2)+3y=1$, so $5y=-3$. Thus $y=-\frac35$ and $x=\frac75$.")

# Absolute-value inequality, rewritten as two linear inequalities.
t = sp.symbols("t")
interval = sp.solveset(sp.Abs(2 * t - 3) <= 5, t, domain=sp.Reals)
mat(g, ALL, r"Solve $|2x-3|\le 5$ by rewriting it as two linear inequalities. Enter the lower and upper endpoints of the solution interval, in that order.",
    sp.Matrix([[interval.inf, interval.sup]]),
    sol=r"$-5\le 2x-3\le 5$. Add $3$: $-2\le 2x\le 8$. Divide by $2$: $-1\le x\le 4$.")

# Domain, composition, and inverse of f(g(x)) = sqrt(x+4).
inner = sp.symbols("s", nonnegative=True)
inverse = sp.solve(sp.sqrt(x + 4) - inner, x)[0].subs(inner, x)
expr(g, ALL, r"Let $f(x)=\sqrt{x}$, defined for $x\ge 0$, and $g(x)=x+4$. Find a formula for $(f\circ g)^{-1}(x)$.",
     sp.simplify(inverse), ["x"],
     sol=r"Compose first: $(f\circ g)(x)=\sqrt{x+4}$, which needs $x+4\ge 0$. Set $y=\sqrt{x+4}$ and square both sides to get $x=y^{2}-4$. The inverse formula is $x^{2}-4$.")

# Slope, and the line through the two points.
x1, y1, x2, y2 = 1, -2, 4, 5
slope = sp.Rational(y2 - y1, x2 - x1)
num(g, ALL, r"A line passes through $(1,-2)$ and $(4,5)$. Find its slope. A fraction is fine.",
    slope, sol=r"Slope is $\dfrac{5-(-2)}{4-1}=\dfrac{7}{3}$. The line is $y+2=\dfrac{7}{3}(x-1)$.")

# Unit circle, a reference triangle (SOH-CAH-TOA), and the Pythagorean identity.
num(g, ALL, r"Find $\cos\dfrac{2\pi}{3}$. Use the $\pi/3$ reference triangle with opposite $\sqrt{3}$, adjacent $1$ and hypotenuse $2$, and keep the quadrant sign.",
    sp.cos(2 * sp.pi / 3),
    sol=r"SOH-CAH-TOA on that triangle gives $\cos(\pi/3)=\frac12$. Quadrant II makes cosine negative, so $\cos(2\pi/3)=-\frac12$. Check the identity: $\left(-\frac12\right)^{2}+\left(\frac{\sqrt{3}}{2}\right)^{2}=1$.")

# Arithmetic series.
k = sp.symbols("k", integer=True)
series_sum = sp.summation(5 + 3 * k, (k, 0, 19))
num(g, ALL, r"Find the sum $5+8+11+\cdots+62$.",
    series_sum, sol=r"The difference is $3$, and $(62-5)/3+1=20$ terms. $S=\dfrac{20}{2}(5+62)=670$.")

# Geometric series as the present value of an annuity.
rate = sp.Rational(5, 100)
years = 4
payment = 500
pv = payment * (1 - (1 + rate)**(-years)) / rate
num(g, ALL, r"An annuity pays $500$ at the end of each year for $4$ years. The interest rate is $5\%$ per year. Find the present value. Give $2$ decimals.",
    pv, dp=2, show=f"{float(pv):.2f}",
    sol=r"This is a geometric series with first term $500/1.05$ and ratio $1/1.05$. The sum is $500\dfrac{1-1.05^{-4}}{0.05}\approx 1772.98$.")
