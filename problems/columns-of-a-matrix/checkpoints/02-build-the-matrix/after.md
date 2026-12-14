## Side by side, not one under the other

$$
B = {{ B | tex }}
$$

First find what the page did not give you: where $e_2$ lands. The point $(1, 1)$ is $e_1 + e_2$, so it lands on the sum of the two landing points. Subtract the one you know: $e_2$ lands on $({{ corner_far | join(", ") }}) - ({{ b1 | join(", ") }}) = ({{ b2 | join(", ") }})$.

Now put the two landing points **side by side**. The place where $e_1$ lands is the first column, and the place where $e_2$ lands is the second. Checkpoint 1 tells you why: $B e_1$ is always the first column of $B$. This gives you a test for any matrix you build: compute $B e_1$ and check that it lands where it should.

The tempting mistake is to write each landing point as a row, the way you write a point, and stack the two rows:

$$
{{ B_rows | tex }}
$$

The four numbers are the same, but the map is different. This matrix sends $e_1$ to its own first column, $({{ b1[0] }}, {{ b2[0] }})$, and not to $({{ b1 | join(", ") }})$.

![The test with $e_1$. Blue: where your map sends $e_1$. Red, dashed: where the stacked matrix sends it.](figure:stacked_rows)

This is the most common mistake with matrices, and the test with $e_1$ finds it every time. A second mistake is to use the landing point of $(1, 1)$ as the second column. The test with $e_2$ finds that one: such a matrix sends $e_2$ to $({{ corner_far | join(", ") }})$, but that is where $e_1 + e_2$ lands.

## What the map does to the sheet

Look at the unit square. Its corners are $(0, 0)$, $(1, 0)$, $(1, 1)$ and $(0, 1)$. They land on $(0, 0)$, $({{ b1 | join(", ") }})$, $({{ corner_far | join(", ") }})$ and $({{ b2 | join(", ") }})$: a parallelogram. Its two edges from the origin are the columns of $B$. Every other square of the grid becomes a copy of this parallelogram.

Your point is $Q = {{ Q_on_basis }}$. On the moved sheet it takes the same walk, along the edges of the parallelogram:

$$
B\,Q = {{ Q_on_columns }} = {{ landing | tex }}
$$

![Left: the unit square and the walk to $Q$. Right: the square has become a parallelogram, and the same walk along its two edges ends where $Q$ lands.](figure:parallelogram_walk)
{% if thin_b %}
Your two columns lie almost on one line, so your map squashes the sheet: the parallelogram is very thin. A later problem, *Undoing a Warp*, measures how much a map squashes.
{% endif %}
## Every linear map has a matrix

Your map was not special. Take any linear map of the plane. Find where it sends $e_1$ and $e_2$, and put the two landing points side by side: that is its matrix. A turn by some angle, a mirror, a slant: each one is a matrix with two rows and two columns, and you can find it this way. There is no formula to remember. The next problems do exactly this.

## Next

Until now you have read columns. A matrix also has rows, and they answer a different question. The next matrix is inside a camera, and it has three rows and three columns.
