## The line that stays

An arrow on the axis has $(R - I)\,v = 0$. So the axis is the null space of

$$
R - I = \frac{1}{ {{ den }} } {{ sh.M | tex }}
$$

Elimination leaves one free variable here, and so one line: every multiple of

$$
v = {{ sh.axis | tex }}
$$

Check it: $Rv = \tfrac{1}{ {{ den }} }\,({{ sh.Nv | join(', ') }}) = v$.

![The same picture with the axis (green, dashed) and an arrow along $v$. Each of the three tips travels on a circle about the axis, from its dashed arrow to its coloured one.](figure:the_axis)

## The angle is in the trace

Choose a basis that fits the turn, with three arrows of length 1: the third along the axis, the first two at a right angle to the axis and to each other. The third arrow stays, and the first two turn in their own plane by $\theta$. So in this basis the matrix of the turn is

$$
\begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

Its trace is $2\cos\theta + 1$, and your $R$ has the same trace:

$$
2\cos\theta + 1 = \frac{ {{ sh.diagonal_sum }} }{ {{ den }} } = {{ sh.tr }} \quad\Longrightarrow\quad \cos\theta = {{ sh.cos }}
$$

That is a turn by about ${{ sh.degrees }}^\circ$. In a turn of the plane, $\cos\theta$ stands in the top left corner of the matrix. In your $R$ that entry is ${{ sh.top_left }}$, which is not $\cos\theta$: the usual basis does not fit your axis. The trace does not depend on that.

In the plane at a right angle to the axis, every arrow turns by the same angle, about ${{ sh.degrees }}^\circ$. So none of them stays on its line. A matrix can keep fewer directions than it has rows: your warp kept two, your turn keeps only its axis.

## What to practise next

You can now find the eigenvalues and eigenvectors of a small matrix, and say what they mean. *Again and Again* puts them to work: it applies one map many times over. That is long work with the matrix itself, and short work along its eigenvectors.
