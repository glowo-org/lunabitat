## Take the line away on paper

The slope of $e^u$ is $e^u$ again, and so is the slope of the slope, and so on. At 0 all of them are 1. Now take a part $b\,u^3$. Its slope is $3b\,u^2$, the next one $6b\,u$, and the one after that $6b$. This must be 1, so $b = \frac{1}{6}$. For $u^4$ you get $\frac{1}{24}$ in the same way:

$$
e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \dots
$$

The first two parts are the line. Take them away on paper, and the gap is what is left:

$$
e^u - 1 - u = \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \dots
$$

Near 0 there is nothing large left that must cancel, so all the digits are good.

`np.expm1(u)` gives $e^u - 1$ with all its digits. But you still have to take $u$ away, and near 0 that cancels again.

## Where to change over

The parts are good near 0, and the formula is good far from it. Somewhere in between, your function changes over.

![How wrong the formula is (orange), and how wrong the parts are (purple), for $u$ of every size. Both axes go in powers of ten. Below the red line, ten digits are correct.](figure:where_to_change)

The first part that you leave out tells you how far you can go. With three parts, up to $\frac{u^4}{24}$, you leave out $\frac{u^5}{120}$. Compared with $\frac{u^2}{2}$ that is $\frac{u^3}{60}$, and it stays below $10^{-10}$ up to about $u = 0.0018$. But the formula is good only from about $0.0015$ on, so there is hardly any room. With eight parts you can change over anywhere from there up to about 0.3.

The slip is to stop at the parabola. For ten digits, $\frac{u^2}{2}$ alone is good only up to about $u = 3 \cdot 10^{-10}$, and the formula is still far from good there.

For watching a model, a few digits are enough, and some training programs use just $\frac{u^2}{2}$. But they often compute in float32, with about 7 digits. There, for a word with $u$ around $0.00001$, the plain formula is usually wrong by hundreds of times the gap itself.

## Next

Near a point, a curve is its line, plus a much smaller parabola, plus parts that are smaller still. The first part that you leave out tells you roughly how wrong you are.

With this you have all the tools of this block. *One Weight, Five Questions* comes next: it asks for each of them once, without help.
