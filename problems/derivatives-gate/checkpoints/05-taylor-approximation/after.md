## What the line leaves out

The slope of the slope is $L''(w) = {{ five.bend_at }}$. At $w = {{ w0 }}$, the curve has these three numbers:

$$
L = {{ five.value }} \qquad L' = {{ five.slope }} \qquad L'' = {{ five.bend }}
$$

The line uses the first two, and the parabola adds a part with the third:

$$
\begin{aligned} \text{line:} \quad & {{ five.value }} {{ five.slope_term }} \cdot {{ five.step }} = {{ five.line }} \\[0.4em] \text{parabola:} \quad & {{ five.line }} + \tfrac{1}{2} \cdot {{ five.bend }} \cdot {{ five.step }}^2 = {{ five.par }} \end{aligned}
$$

![Left: your step, with the loss (blue), the line (orange), the parabola (purple) and the reach (green). Right: the end of the step, larger.](figure:line_and_parabola)

After the step, the loss is really ${{ five.true }}$. So the line is too low: the curve bends up, and the slope gets flatter on the way down. The parabola bends too, and it is wrong by only ${{ five.miss }}$.

The line and the parabola are $\frac{1}{2} \cdot {{ five.bend }} \cdot h^2$ apart after a step $h$. At the reach this is ${{ limit }}$:

$$
h = \sqrt{\frac{2 \cdot {{ limit }} }{ {{- five.bend -}} }} {{ five.reach }}
$$

Your step is longer than that, so for this limit the line is not good enough.

The slip here is to forget the half in front of $L''$. Then the parabola gives ${{ five.slip }}$, which is too high.

If this checkpoint was harder than it should be, the practice problem for it is *How Far a Line Holds*.

## The block is done

With this gate accepted, the block *Derivatives of one variable* is behind you.

You can now say what a small change of one number does to everything that depends on it, which value of it is the best one, and how far you can trust a straight line. A real network has many weights that are not frozen, and each of them has a slope of its own. The next block, *Gradients and gradient descent*, puts all these slopes into one arrow and walks downhill with it.

The chain rule, the slope of the log-loss and the step against the slope come back in *A Hidden Layer by Hand*. There you work out the slope of the loss for every weight of a small network, and you train it with them.

This gate asks for no code. If you skipped *How Far a Line Holds*, try it now: at its end you write a short function.
