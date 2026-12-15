## A column: where one input goes

Pure {{ colour }} is the basis vector $e_{{ j + 1 }}$: one step along the {{ colour }} axis and no step along the others. So its corrected colour is column {{ j + 1 }} of $M$, and there is nothing to compute:

$$
M e_{{ j + 1 }} = {{ column | tex }}
$$

A column tells you where one input goes: how raw {{ colour }} is spread over the three corrected channels.

![Raw {{ colour }} goes out on three wires. The numbers on the wires are column {{ j + 1 }} of $M$. On the right: the colour that comes out.](figure:column_fan)

Its {{ negatives | join(" and ") }} {{ "entries are" if negatives | length > 1 else "entry is" }} negative. That would mean less than no light, which no screen can show, so the camera later sets such values to 0. But a real sensor almost never reports a pure raw colour. The three bands overlap, so light that reaches the {{ colour }} pixels also leaves a little on the others. The negative entries of $M$ remove that extra part.

## A row: what one output listens to

Now look from the other end of the wires. Take the {{ channel }} entry of $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$. It collects the {{ channel }} entry of each column:

$$
\text{corrected {{ channel }}} = {{ entry_i }}
$$

In $M$, these three numbers stand next to each other: they are row {{ i + 1 }}. They are your weights: $({{ row | join(", ") }})$. A row tells you what one output listens to: how much the corrected {{ channel }} takes from each raw channel.

![Three wires arrive at the corrected {{ channel }}. The numbers on them are row {{ i + 1 }} of $M$. The purple wire also belongs to the column above.](figure:row_fan)

Your column and your row meet in one entry of $M$: the ${{ shared }}$ in row {{ i + 1 }} and column {{ j + 1 }}. It says how much of raw {{ colour }} goes into the corrected {{ channel }}{% if shared == 0 %} (nothing, in your camera){% endif %}. The two answers share only this one number. If you confuse a row with a column, pure {{ colour }} comes out as row {{ j + 1 }}, $({{ row_of_colour | join(", ") }})$, and that is not what the camera produces.

## A row times a vector is a dot product

For your raw pixel, the corrected {{ channel }} is

$$
({{ row | join(", ") }}) \cdot ({{ raw | join(", ") }}) = {{ row_dot_raw }} = {{ value }}
$$

You have seen this before. It is the dot product of *Nearest by Distance, Nearest by Angle*, between a row of the matrix and the vector. So there are two ways to compute a matrix times a vector, and they always give the same result:

- **by columns**: one linear combination of whole vectors, $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$;
- **by rows**: one dot product for each entry of the result.

For your pixel, both give

$$
M \begin{bmatrix} {{ raw | join(" \\\\ ") }} \end{bmatrix} = {{ raw_on_columns }} = {{ M_raw | tex }}
$$

![Your raw pixel before and after the correction. The bars share one scale, and each swatch is shown at full brightness. The three numbers are further apart than before, so the colour is less pale.](figure:corrected_pixel)

Both ways add the same nine products, only in a different order. Columns are the better way to see what a matrix does. Rows are how it is usually computed.

## Why grey stays grey

Add the numbers of any row of your $M$: the sum is 1. Now put in a grey pixel $(g, g, g)$. Each corrected value is $g$ times the sum of one row, so it is $g$ again. Grey comes out as grey.

![A grey pixel before and after your $M$: nothing changes.](figure:grey_stays)

Real camera matrices are built the same way. First the white balance makes a neutral surface give the same value in all three raw channels. Then the rows of the colour-correction matrix sum to 1, so the correction can change colours but never adds colour to a grey. You see this at once when you read the matrix by rows.

## Next

$M$ has three rows and three columns: three numbers go in, and three come out. But the two ways of reading a matrix do not need these two counts to be equal.
