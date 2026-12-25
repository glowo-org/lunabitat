## One over a small number

Take the readings apart along $u_1$ and $u_2$, divide each part by its singular value, and put the point together along $v_1 = {{ k4.v1 }}$ and $v_2 = {{ k4.v2 }}$, the columns of $V$:

$$
U^\top b = {{ k4.c | tex }} \quad\longrightarrow\quad {{ k4.scaled | tex }} \quad\longrightarrow\quad A^+ b = {{ k4.sum }} = {{ k4.X | tex }}
$$

The exact readings give $U^\top b_0 = ({{ k4.c0 | join(',\\ ') }})$: only the second number differs. So the error of your cameras lies along $u_2$, and its length is ${{ k4.err }}$. $\Sigma^+$ has $\frac{1}{\sigma_2} = 10$ in that place, so it multiplied the error by 10. Your answer is ${{ k4.move }}$ away from the true point, $X_0 = {{ k4.true_sum }}$.

![The lines of the readings that came, from close by. Now they cross at $A^+ b$ (green). The true point $X_0$ lies between them, close to both. The purple point is the cut answer.](figure:error_grows)

The method is not at fault. $A$ is square and has an inverse, and then the pseudo-inverse is that inverse: $A^+ = A^{-1}$. Solving the two equations exactly gives this same point. The fault is with the cameras. They look almost the same way, so they hardly measure where the point is along their lines of sight. What they report about it is mostly noise.

## What the cut does

The cut gives that direction up:

$$
V\,\Sigma^+_{\text{cut}}\,U^\top b = {{ k4.cut_sum }} = {{ k4.cut | tex }}
$$

It has no part along $v_2$, exactly as if the two cameras looked the same way, as in the last step. The error cannot reach it. But it is not the true point either: it is ${{ k4.lost }}$ away, the part of $X_0$ along $v_2$, which it gave up. Here that costs less than the error of ${{ k4.move }}$. For a point further out along $v_2$ it would cost more.

`np.linalg.pinv(A)` gives your first answer: on its own it cuts only what is 0 up to rounding. `np.linalg.pinv(A, rcond=0.05)` gives the second: it cuts every singular value below 0.05 times the largest. How large `rcond` should be depends on your noise. *How Much an Error Grows* measures, for any matrix, how much it can enlarge an error.

## What to practise next

The pseudo-inverse leads back what can be led back, and sends the rest to 0. That one rule gave least squares, the shortest answer and the cut. But when every equation has 0 on its right-hand side, $A^+ b$ is the zero vector, and that tells you nothing. *Lines That Almost Meet* looks for the best answer that is not zero.
