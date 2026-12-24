## The leftover is orthogonal to $a$

All the multiples $g\,a$ lie on one line, and the point of that line nearest to $b$ is the projection of $b$ onto $a$. So the leftover of the best gain is **orthogonal** to $a$, and this alone fixes the gain:

$$
a \cdot (b - g\,a) = 0 \quad\Longrightarrow\quad g = \frac{a \cdot b}{a \cdot a}
$$

With your patch:

$$
a \cdot b = {{ gain.ab_work }} = {{ gain.ab }} \qquad a \cdot a = {{ gain.aa_work }} = {{ gain.aa }}
$$

$$
g = {{ gain.g_work }} \qquad e = b - g\,a = {{ gain.left | tex }}
$$

![Each of your pixels as a point: its brightness in photo {{ scaled }} across, in photo {{ other }} up. The green line is $b = g\,a$, and each purple segment is one leftover.](figure:gain_line)

No pixel is fitted exactly: the best gain is a compromise between the four. But the leftover has no part along $a$:

$$
a \cdot e = {{ gain.check }} = 0
$$

This is why no other gain does better. Any other gain moves $g\,a$ along the line, away from the foot of the perpendicular, and by Pythagoras the leftover gets longer.

## The ratio of the sums

It is tempting to divide the sum of $b$ by the sum of $a$: ${{ gain.ratio_work }}$. With this gain the leftovers add up to zero, so the leftover is orthogonal to $(1, 1, 1, 1)$, but not to $a$. The sum of its squares is about ${{ gain.sse_ratio }}$. Yours is {{ gain.sse }}.

## The mean is a fit too

Now put $\mathbf{1} = (1, 1, 1, 1)$ in the place of $a$, and ask which single number $c$ is closest to all four pixels of $b$:

$$
c = \frac{\mathbf{1} \cdot b}{\mathbf{1} \cdot \mathbf{1}} = \frac{ {{ gain.b_sum }} }{4} = {{ gain.mean_b }}
$$

That is the mean of $b$, the simplest least-squares fit there is.

## Next

A line has two unknowns, a slope and an intercept. What does the right angle become then?
