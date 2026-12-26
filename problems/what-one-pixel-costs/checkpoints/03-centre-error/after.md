## From the inside to the outside

Call what stands under the root $q$. Only $x$ changes, and {{ y }} stays as it is, so the second part of the sum has the slope 0:

$$
q = x^2 + {{ show.yy }} \qquad \text{has the slope } 2x \text{ in } x
$$

The distance is a power of $q$:

$$
d = q^{1/2} \qquad \text{has the slope } \tfrac{1}{2}\,q^{-1/2} = \frac{1}{2\sqrt{q}} = \frac{1}{2d} \text{ in } q
$$

Multiply the two:

$$
\text{slope of } d \text{ in } x = \frac{1}{2d} \cdot 2x = \frac{x}{d}
$$

This is the **chain rule**. At $t = {{ time }}$ the object has moved $x = {{ show.x }}$ pixels, and $d = {{ show.d }}$. So one more pixel of the slide costs ${{ show.slope }}$ of a pixel. And $x$ grows by {{ speed }} per frame, one more link of the chain:

$$
{{ speed }} \cdot \frac{ {{- show.x -}} }{ {{- show.d -}} } = {{ show.rate }}
$$

Why multiply? A slope is an exchange rate. A small change of $x$, times $2x$, is the change of $q$. That change, times $\frac{1}{2d}$, is the change of $d$.

![The distance over the slide, with its slope at $x = {{ show.x }}$ and at the slide you had to find. The dashed line has the slope 1.](figure:distance_curve)

The curve starts flat. The box is already {{ y }} pixels off, so the first pixel to the side costs almost nothing. Far away, each pixel costs almost a whole one. In between, the slope is ${{ show.share }}$ when $\frac{x}{d} = {{ show.share }}$. Square both sides, with $d^2 = x^2 + {{ show.yy }}$:

$$
{{ show.q2 }}\,x^2 = {{ show.p2 }}\,(x^2 + {{ show.yy }}) \quad\Longrightarrow\quad {{ show.r2 }}\,x^2 = {{ show.p2 }} \cdot {{ show.yy }}
$$

Now take the root on both sides:

$$
x = {{ show.leg_ratio }} \cdot {{ y }} = {{ show.x1 }}
$$

## The slope inside

The slip is to stop at $\frac{1}{2d} {{ show.outer }}$. That says how fast $d$ changes with $q$. But the object moves along $x$, and $q$ changes ${{ show.inner }}$ times as fast as $x$.

## Next

You now have three tools: powers, products, and a formula inside another one. The IoU of the slide needs all three.
