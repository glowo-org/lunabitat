## Half of the second derivative

Write $r = \sqrt{t^2 + {{ s }}^2}$. The slope of $r$ is $\frac{t}{r}$, as you know from checkpoint 1. Your $x'(t)$ is ${{ show.front }}\frac{t}{r}$, a fraction in which the top and the bottom both change. The quotient rule gives

$$
\left(\frac{t}{r}\right)' = \frac{1 \cdot r - t \cdot \frac{t}{r}}{r^2} = \frac{r^2 - t^2}{r^3} = \frac{ {{- s -}} ^2}{r^3}
$$

because $r^2 - t^2$ is ${{ s }}^2$. At $t = {{ t0 }}$ this makes $x''({{ t0 }}) = {{ show.dot }}\frac{ {{- s -}} ^2}{ {{- show.r0 -}} ^3} = {{ show.bend }}$.

Now the parabola. Its last term $a\,h^2$ has the slope $2a\,h$, and the slope of that is $2a$. This must be $x''({{ t0 }})$, so $a$ is **half** of it:

$$
a\,h^2 = \frac{1}{2} \cdot {{ show.bend_par }} \cdot (-{{ show.step }})^2 = {{ show.adds }}
$$

Of the miss, this leaves ${{ show.miss }} - {{ show.adds_par }} = {{ show.miss2 }}$.

![The end of your step, enlarged. Blue: the curve. Orange: the line. Purple: the parabola. Green: what each of them misses.](figure:two_misses)

The slip is to forget the half. Then the term would be {{ show.twice }} in size, more than the whole miss.

## The parts of a curve

This works for any smooth curve $f$, near any point $x$:

$$
f(x + h) \approx f(x) + f'(x)\,h + \tfrac{1}{2} f''(x)\,h^2
$$

It is called a **Taylor approximation**. You can go on in the same way: add a part with $h^3$ so that one more slope agrees, then one with $h^4$, and so on. When the step is short, each part is much smaller than the one before.

Many samplers use the parabola's part. They run the network a second time within the step, and the second slope tells them how fast the slope changes.

## Next

A sampler does not know the curve, so it never sees its miss. How can it know that a step is too long?
