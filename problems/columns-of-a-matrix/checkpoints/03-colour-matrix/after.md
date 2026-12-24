## A column for one input, a row for one output

Pure {{ colour }} is the basis vector $e_{{ j + 1 }}$, so its corrected colour is column {{ j + 1 }} of $M$, as in checkpoint 1: $({{ column | join(", ") }})$. A column tells you what becomes of one input.

Now look at one output. The {{ channel }} entry of $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$ collects the {{ channel }} entry of each column:

$$
\text{corrected {{ channel }}} = {{ entry_i }}
$$

In $M$, these three numbers stand next to each other: your weights are row {{ i + 1 }}, $({{ row | join(", ") }})$. **A row tells you which inputs one output uses, and how much of each.**

![Three wires arrive at the corrected {{ channel }}, one from each raw channel. The numbers on them are row {{ i + 1 }} of $M$.](figure:row_fan)

The slip is to mix up the two. Row {{ j + 1 }}, $({{ row_of_colour | join(", ") }})$, is what the corrected {{ colour }} uses. It is not what becomes of pure {{ colour }}.

## A row times a vector is a dot product

For your raw pixel, the corrected {{ channel }} is the dot product of row {{ i + 1 }} and the pixel:

$$
({{ row | join(", ") }}) \cdot ({{ raw | join(", ") }}) = {{ row_dot_raw }} = {{ value }}
$$

The other two rows give the other two entries:

$$
M \begin{bmatrix} {{ raw | join(" \\\\ ") }} \end{bmatrix} = {{ M_raw | tex }}
$$

So **each entry of a matrix times a vector is the dot product of one row with the vector**. This is the same combination of the columns as before, only added up one entry at a time. Read the columns to see what a matrix does; use the rows to compute.

## Next

$M$ has three rows and three columns: three numbers go in, and three come out. The two counts do not have to be equal.
