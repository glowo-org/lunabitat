## Put the landing points side by side

The columns of $B$ are the places where $e_1$ and $e_2$ land. The first was given. For the second, look at the point $(1, 1)$: it is $e_1 + e_2$, so it lands on the sum of the two landing points. Subtract the one you know, and $e_2$ lands on

$$
({{ corner_far | join(", ") }}) - ({{ b1 | join(", ") }}) = ({{ b2 | join(", ") }})
$$

Side by side, the two landing points are the matrix, and $Q = {{ Q_on_basis }}$ makes its walk along them:

$$
B = {{ B | tex }} \qquad \qquad B\,Q = {{ Q_on_columns }} = {{ landing | tex }}
$$

Your map was not special. Every map that keeps the origin in place and the grid lines straight, parallel and evenly spaced has a matrix, and you find it with one question asked twice: where does $e_1$ land, and where does $e_2$ land?

## The test with $e_1$

The most common mistake is to write each landing point as a row, the way you write a point, and to put one under the other:

$$
{{ B_rows | tex }}
$$

The four numbers are the same, but the map is different. This matrix sends $e_1$ to its own first column, $({{ b1[0] }}, {{ b2[0] }})$, and not to $({{ b1 | join(", ") }})$.

![Blue: where your map sends $e_1$. Red, dashed: where the matrix with the landing points as rows sends it.](figure:stacked_rows)

So test every matrix you build: is its first column the place where $e_1$ should land?

## Next

Until now you have read columns. A matrix also has rows, and they answer a different question. The next matrix is inside a camera.
