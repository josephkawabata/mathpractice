# Still math: all the math you should still be able to do

Practice questions for the durable core math in five UVic courses:
MATH 348 (Numerical Methods), ECON 365 (Econometrics I), ECON 366 (Econometrics II),
ECON 468 (Financial Econometrics) or STAT 457 (Time Series Analysis), and STAT 450 (Mathematical Statistics II).

The idea: in Calculus II you learn many special integral tricks, but later you only need a few key integrals.
The same is true across these courses. The site has 11 skill groups. Each group has:

- a short card: what you should still be able to do
- a "safe to forget" note
- 8 to 13 practice questions, each tagged with the courses that need it (a course filter is at the top)

104 questions in total. No hints. The answer and a short reason stay hidden until you press **Show answer**.
Progress (solved, tried, answer shown) is saved in your browser with `localStorage`.

## How answers are entered

- **Number:** type a number, a fraction such as `3/4`, or an expression such as `e^2` or `sqrt(2)`. Questions that say "to 3 decimals" accept a difference of up to one unit in the last place.
- **Expression:** type a formula such as `x + 2x ln(x)`. Use `^` for powers, `*` or a plain product such as `2x` for multiplication, `ln()` or `log()` for the natural log, and `exp()` for e^x. It is checked by comparing values at many points, so any equal form is accepted.
- **Matrix or vector:** one box per entry. Each box takes a number or a fraction.
- **Multiple choice:** pick one option.

## Tech

Plain HTML, CSS and JavaScript. There is no build step and no server code, so GitHub Pages serves it directly.
Math is rendered with [KaTeX](https://katex.org/) (copied into `vendor/`, so the site works offline and needs no CDN).
All paths are relative, so the site works at any base path, for example `https://josephkawabata.github.io/mathpractice/`.

```
index.html          page shell
style.css, app.js   styles, router and answer checking
mathparse.js        small safe expression parser (no eval)
data/questions.js   generated question bank
vendor/             KaTeX (JS, CSS, woff2 fonts) and its licence
tools/              Python source of the questions (not needed to serve the site)
```

## Editing the questions

Questions live in `tools/q1_4.py`, `tools/q5_8.py` and `tools/q9_11.py`.
Every answer is computed in code with sympy, numpy or scipy, not typed by hand.
To rebuild `data/questions.js`:

```
pip install sympy numpy scipy
python3 tools/build.py
```

## Deploy to GitHub Pages

The target is the existing repository `josephkawabata/mathpractice`, which holds an older site
(`index.html`, `script.js`, `styles.css`).

1. Copy everything in this folder, including the hidden `.nojekyll` file, into the repository root.
   `index.html` must be at the root.
2. The old `script.js` and `styles.css` are not used by the new site. Delete them (or keep them in an `old/` folder).
3. Commit and push to `main`.
4. In the repository: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**.
   (Pages is already enabled on this repository. Check that the source is still `main` / root.)
5. The site appears at `https://josephkawabata.github.io/mathpractice/` after about a minute.

To run it locally: `python3 -m http.server` in this folder, then open `http://localhost:8000/`.

KaTeX is MIT licensed (see `vendor/KATEX-LICENSE`).
