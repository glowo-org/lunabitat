## The direction of $y$ is part of the answer

$$
B = {{ B | tex }}
$$

The columns are where the step sends $e_1 = (1, 0)$ and $e_2 = (0, 1)$, on a screen with $y$ down.

{% if kind != "shear" -%}
Count angles on the [unit circle](concept:unit-circle), from the positive $x$ axis towards the positive $y$ axis. {% endif -%}
{% if kind == "turn" -%}
With $y$ down, they grow clockwise. Your turn is {{ sense }}, so it {{ "adds" if show.t > 0 else "takes" }} ${{ deg }}^\circ$ {{ "to" if show.t > 0 else "off" }} the angle of every arrow: $e_1$ lands at ${{ show.t }}^\circ$, and $e_2$ at ${{ e2_turned }}^\circ$.
{%- elif kind == "mirror" -%}
With $y$ down, a line that you see run from the {{ runs }} is at ${{ show.s }}^\circ$. A mirror moves an arrow to the other side of the line, at the same angle from it. So $e_1$ lands at ${{ show.double }}^\circ$, twice the angle of the line, and $e_2$ lands at ${{ show.e2_at }}^\circ$.
{%- elif axis == "x" -%}
With $y$ down, the point ${{ dist }}$ units above the origin is $({{ show.start | join(', ') }})$, and it slides to $({{ show.end | join(', ') }})$. A shear along $x$ moves a point by $k$ times its $y$, so $k \cdot {{ "(" ~ show.across ~ ")" if show.across < 0 else show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_1$ stays where it is, and $e_2$, with $y = 1$, lands on $(k, 1)$.
{%- else -%}
With $y$ down, a point that you see go {{ toward }} moves towards {{ "positive" if show.move > 0 else "negative" }} $y$: the point $({{ show.start | join(', ') }})$ slides to $({{ show.end | join(', ') }})$. A shear along $y$ moves a point by $k$ times its $x$, so $k \cdot {{ show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_2$ stays where it is, and $e_1$, with $x = 1$, lands on $(1, k)$.
{%- endif %}

![Where $e_1$ and $e_2$ (faint) land. Left: on your screen. Right: the same words on squared paper, where $e_2$ points up.](figure:landed)

The slip here is to think of squared paper, where $y$ points up. There the same words give another matrix:

$$
B' = {{ show.other_frame | tex }}
$$

If this checkpoint was harder than it should be, the practice problem for it is *Rotation, Scale, Shear, Mirror*.

## Next

Both steps of the pipeline as one matrix.
