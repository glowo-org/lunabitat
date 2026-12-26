---
title: The curve as a formula
kind: answer
fields: [q1, q2, m]
label_q1: "The slope of $f(x) = {{ show.f_tex }}$ from ${{ x0 }}$ to ${{ x0 }} + h$, for $h = 0.1$"
label_q2: "The slope from ${{ x0 }}$ to ${{ x0 }} + h$, for $h = 0.01$"
label_m: "The derivative $f'({{ x0 }})$, the number on which the slopes settle"
---
The table gave you an average over {{ show.run }} greys. To get the slope at one single grey, you need the curve itself.

From here on, greys run from 0 (black) to 1 (white), as image code often keeps them. The grey {{ v[2] }} of your table is now {{ v[2] }}/255. This is the formula from which your table was made, before rounding:

$$
f(x) = {{ show.f_tex }}
$$

$x$ is a grey in the photo, and $f(x)$ is the grey on the screen.

Take the grey $x_0 = {{ x0 }}$, and a second grey that is lighter by a small **step** $h$. The slope from $x_0$ to $x_0 + h$ is what it was in the table: the change on the screen, divided by the change in the photo.

![Left: your curve. Right: the small square around $x_0 = {{ x0 }}$, larger, with the step $h = 0.1$ (orange) and the change on the screen (purple).](figure:one_step)

Now let the step shrink: $h = 0.1$, then $0.01$, then $0.001$, and so on. The two greys come together, and the slope changes less and less. It settles on one number.

That number is the slope of the curve **at** $x_0$. It is called the **derivative** of $f$ at $x_0$, and it is written $f'(x_0)$.

## What to submit

- The slope from ${{ x0 }}$ to ${{ x0 }} + h$ for $h = 0.1$, and the one for $h = 0.01$. Do not round them: both are short decimals.
- The derivative $f'({{ x0 }})$: the exact number on which the slopes settle when $h$ shrinks towards 0.

<!-- hints -->
The slope for $h$, before $h$ gets a number?

<!-- hint -->
The change on the screen, multiplied out: what is in every term?
<!-- /hints -->
