## The part grows with the square of the step

At the end of the reach, the parabola's part has the size of the limit. Solve for the step:

$$
\frac{1}{2}\,|x''(t)|\,h^2 = {{ show.limit }} \quad\Longrightarrow\quad h = \sqrt{\frac{ {{- show.two_limits -}} }{|x''(t)|}}
$$

From checkpoint 2, the size of $x''(t)$ is ${{ show.size }}\frac{ {{- s -}} ^2}{r^3}$, where the root $r$ is {{ show.r0 }} at $t = {{ t0 }}$ and {{ show.r1 }} at $t = {{ t1 }}$. So

$$
\begin{array}{r|r|r} t & |x''(t)| & \text{reach} \\ \hline {{ t0 }} & {{ show.bend0_size }} & {{ show.early }} \\ {{ t1 }} & {{ show.bend1_size }} & {{ show.late }} \end{array}
$$

The numbers in the table are rounded. At the end of the reach from $t = {{ t0 }}$, the line really misses by about {{ show.really }}, not by ${{ show.limit }}$, because the parts after the parabola add to it. So the parabola's part does not give you the exact miss, but it tells you roughly how large the miss is.

Your step of {{ show.step }} from $t = {{ t0 }}$ was about {{ show.ratio }} times as long as the reach. The parabola's part was the square of that, {{ show.over }} times the limit.

The slip is to forget the square, and to make the step {{ show.over }} times shorter, as many times as the part was too large. That gives {{ show.short }}, and there the part is only about {{ show.short_part }}. Such a step is shorter than it has to be.

## The curve bends more when the noise is low

The lower the noise, the smaller $r$, and the larger the size of $x''(t)$. So the reach gets shorter and shorter while the noise falls:

![The whole way of your pixel, with every step as long as the reach where it starts. The last one is cut off at 0.](figure:shrinking_steps)

Many real samplers do that too: they take long steps while the noise is strong, and short ones at the end.

## Next

Here you wanted the miss to be small. In the last checkpoint the miss itself is the number you want, with ten correct digits.
