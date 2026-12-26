---
title: The best line at one grey
kind: answer
fields: [line]
label_line: "The tangent of $f(x) = {{ show.f_tex }}$ at the grey ${{ x1 }}$, written as $m\,x + b$: the contrast $m$ in the top box, the brightness $b$ in the bottom box"
---
Some programs have no curve, only two sliders: **contrast**, $m$, and **brightness**, $b$. In the simplest of them, the two make a straight line:

$$
\text{grey on the screen} = m\,x + b
$$

No straight line does what your curve does to the whole photo:

$$
f(x) = {{ show.f_tex }}
$$

But for the greys near one grey, a line can come very close. Take the grey $x_1 = {{ x1 }}$. The best line there agrees with the curve in two things:

- it turns $x_1$ into the same grey as the curve does, $f(x_1)$;
- it has the slope of the curve at $x_1$, which is $f'(x_1)$.

This line is called the **tangent** of the curve at $x_1$.

![Your curve, and the point where the tangent touches it.](figure:your_point)

## What to submit

The tangent at $x_1 = {{ x1 }}$: its $m$ in the top box, its $b$ in the bottom box. $b$ may be negative.

<!-- hints -->
What the line turns $x_1$ into, written in two ways?
<!-- /hints -->
