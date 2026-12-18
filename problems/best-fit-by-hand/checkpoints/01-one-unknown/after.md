## What the gain leaves

Your two dot products are

$$
a \cdot b = {{ gain.ab_work }} = {{ gain.ab }} \qquad a \cdot a = {{ gain.aa_work }} = {{ gain.aa }}
$$

so the best gain is $g = {{ gain.g_work }}$. Photo {{ scaled }} times this gain, and what it still misses in photo {{ other }}:

$$
g\,a = {{ gain.ga | tex }} \qquad e = b - g\,a = {{ gain.left | tex }}
$$

![Your four pixels again, with the line $b = g\,a$ (green). Each purple segment is one leftover: how far the pixel lies above or below the line.](figure:gain_line)

No pixel is fitted exactly: all four leftovers are different from zero. The best gain is not the gain of any one pixel. It is a compromise between the four.

Now make the check that matters, and dot the leftover with $a$:

$$
a \cdot e = {{ gain.check }} = 0
$$

The leftover has no part along $a$. This is why no other gain does better. Another gain moves $g\,a$ along the line of $a$, away from the foot of the perpendicular, and by Pythagoras the leftover gets longer.

## The same thing, to hold

Least squares with one unknown is the projection of *Along the Line and Away from It*: $g\,a$ is the shadow of $b$ on $a$. Below is the two-pixel patch of the brief. Drag the tip of $b$ and watch the dashed leftover. It always meets the shadow at a right angle.

![The two-pixel patch: $a$ (blue), $b$ (orange), the shadow $g\,a$ (purple) and the leftover (dashed). Put the tip of $b$ on $(6, 3)$, on the line of $a$: the leftover is gone. Only then does one gain serve both pixels.](figure:drag_the_patch)

<!-- page -->

## Three gains that look right

- **The ratio of the sums.** The sum of $b$ over the sum of $a$: ${{ gain.ratio_work }}$. With this gain the leftovers add up to zero. That makes the leftover orthogonal to $(1, 1, 1, 1)$, not to $a$.
- **The mean of the ratios.** The four pixels ask for {{ gain.asks }}, and their mean is {{ gain.mean }}. Here a dark pixel counts as much as a bright one. But the same noise changes the ratio of a dark pixel much more.
- **The other photo scaled.** The gain that takes $b$ to $a$ is $\frac{a \cdot b}{b \cdot b} = {{ gain.back_work }}$. That answers another question. It is not even $1 / g$, which is ${{ gain.inverse }}$. Least squares does not treat the two vectors alike. One is scaled, and the other is the target.

The sum of your squared leftovers is {{ gain.sse }}. The ratio of the sums leaves about ${{ gain.sse_ratio }}$, and the mean of the ratios about ${{ gain.sse_mean }}$.

![The sum of the squared leftovers for every gain. It is a parabola, and your $g$ is its lowest point (green). The ratio of the sums and the mean of the ratios (red) lie higher on it. The vertical axis does not start at 0, so that the three points can be told apart.](figure:sum_of_squares)

## A column of ones

The formula has a second use. Forget photo {{ scaled }} for a moment and ask: which single brightness $c$ is closest to all four pixels of $b$? The four equations are $c \cdot 1 = b_i$. The known vector is now $\mathbf{1} = (1, 1, 1, 1)$, and the formula gives

$$
c = \frac{\mathbf{1} \cdot b}{\mathbf{1} \cdot \mathbf{1}} = \frac{ {{ gain.b_sum }} }{4} = {{ gain.mean_b }}
$$

That is the mean of $b$. So the mean is a least-squares fit, the simplest one there is: the one number that leaves the shortest leftover. And when code subtracts the mean from a patch, as *Template Matching by ZNCC* does, the patch that remains is this leftover. It is orthogonal to $\mathbf{1}$: its entries add up to zero.

## Next

One unknown gave one condition: the leftover is orthogonal to $a$. A line has two unknowns, a slope and an intercept. The next checkpoint shows what the condition becomes then.
