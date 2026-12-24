## The columns are where the basis vectors land

The vector $e_{{ k }}$ asked for {% if k == 1 %}one step along the first arrow and no step along the second{% else %}no step along the first arrow and one step along the second{% endif %}:

$$
A e_{{ k }} = {{ ek[0] }}\,a_1 + {{ ek[1] }}\,a_2 = {{ (a1 if k == 1 else a2) | tex }}
$$

So the answer is column {{ k }} of $A$, unchanged. In the same way, $e_{{ other }}$ (one step {% if other == 1 %}to the right{% else %}up{% endif %}) gives the other column.

The vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$ are called the **standard basis vectors** of the plane, and multiplying by $A$ is a **map**: a vector goes in, and another vector comes out. So the columns of a matrix have a meaning:

- column 1 is where $A$ sends $e_1$;
- column 2 is where $A$ sends $e_2$.

## Every other vector follows them

Your $x$ is a walk too, along the two basis vectors. Compare it with what you computed:

$$
x = {{ x_on_basis }} \qquad \qquad A x = {{ x_on_columns }} = {{ Ax | tex }}
$$

The coefficients are the same. Only the arrows changed: $a_1$ replaced $e_1$, and $a_2$ replaced $e_2$. This is all a matrix does: it moves the two basis vectors, and every other vector makes the same walk on the moved arrows.

![Left: the walk to $x$ on the unit squares. Right: the same walk on the parallelograms of $a_1$ and $a_2$ ends at $Ax$.{% if thin_a %} They are very thin, because your two columns lie almost on one line.{% endif %}](figure:same_recipe)

![Your $A$ as a map of the plane: the blue tip is where $e_1$ lands, the orange tip where $e_2$ lands, and the grid and the letter F follow them. Put the blue tip on $(0, 4)$ and the orange tip on $(-4, 0)$: the sheet makes a quarter turn, and every length on it becomes 4 times as long.](figure:drag_the_map)

The slip is to combine the **rows** of $A$ instead of its columns. That gives a different vector:

$$
{{ x_on_rows }} = ({{ rows_combined | join(", ") }})
$$

## Next

Now the opposite direction: you get a map of the plane, and you look for its matrix.
