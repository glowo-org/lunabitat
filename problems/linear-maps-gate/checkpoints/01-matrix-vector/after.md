## Your two points fix the whole map

From your two points you can build $e_1 = (1, 0)$ and $e_2 = (0, 1)$:

$$
e_1 = {{ show.e1_on }} \qquad e_2 = {{ show.e2_on }}
$$

A linear map keeps such combinations. So $e_1$ and $e_2$ land on the same combinations of the two images:

$$
A e_1 = {{ show.e1_lands }} \qquad A e_2 = {{ show.e2_lands }}
$$

![The unit square, and the parallelogram that $A$ makes of it.](figure:columns_of_A)

These two landing points are the columns of $A$, and every other point follows them. Your corner is $Q = {{ show.q_on_basis }}$, so

$$
A = {{ A | tex }} \qquad A\,Q = {{ show.q_on_columns }} = ({{ show.Aq | join(', ') }})
$$

The slip here is to write the two given images as the columns of $A$. They are where your two points land, not where $e_1$ and $e_2$ land.

If this checkpoint was harder than it should be, the practice problem for it is *Where the Basis Lands*.

## Next

The second step of the pipeline. It comes in words, not in numbers.
