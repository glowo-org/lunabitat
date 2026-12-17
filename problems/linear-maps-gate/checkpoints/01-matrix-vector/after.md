## What the result shows

$$
A = {{ A | tex }}
$$

Look at the two points you were given. You can build $e_1 = (1, 0)$ and $e_2 = (0, 1)$ from them:

$$
e_1 = {{ show.e1_on }} \qquad e_2 = {{ show.e2_on }}
$$

A linear map keeps such combinations. So $e_1$ lands on the same combination of the two images, and so does $e_2$:

$$
A e_1 = {{ show.e1_lands }} \qquad A e_2 = {{ show.e2_lands }}
$$

![The unit square, and the parallelogram that $A$ makes of it. Its sides $Ae_1$ and $Ae_2$ are the columns of $A$.](figure:columns_of_A)

The two landing points stand side by side in $A$, as its columns. Written one under the other, as rows, the same four numbers make the matrix of another map.

The corner is $Q = {{ show.q_on_basis }}$, so it lands on the same combination of the columns:

$$
A\,Q = {{ show.q_on_columns }} = ({{ show.Aq | join(', ') }})
$$

![The patch (dashed) after the first step (purple). Its corner $Q$ lands on $AQ$.](figure:patch_moves)

If this checkpoint was harder than it should be, the practice problem for it is *Where the Basis Lands*.

## Next

The second step of the pipeline. It comes in words, not in numbers.
