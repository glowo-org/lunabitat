## What the result shows

$$
B = {{ B | tex }}
$$

Its columns are the places where the step sends $e_1 = (1, 0)$ and $e_2 = (0, 1)$: $\left({{ show.e1[1:-1] }}\right)$ and $\left({{ show.e2[1:-1] }}\right)$.

![Where $e_1$ and $e_2$ (faint) land. Left: on your screen, with $y$ down, under $B$. Right: on squared paper, with $y$ up, under $B'$, the matrix of the same words there. The step is the same on both: the same line, turn or slide. But $e_2$ points down on the screen and up on paper, so it lands somewhere else, and the matrix changes.](figure:landed)

{% if kind == "turn" -%}
On a screen, with $y$ down, an arrow that swings from the positive $x$ axis towards the positive $y$ axis moves clockwise. Your turn is {{ sense }}, so it {{ "adds" if show.t > 0 else "takes" }} ${{ deg }}^\circ$ {{ "to" if show.t > 0 else "off" }} the angle of every arrow (angles counted from the positive $x$ axis towards the positive $y$ axis). On the unit circle, $e_1$ goes from $0^\circ$ to ${{ show.t }}^\circ$, and $e_2$ from $90^\circ$ to ${{ show.t_e2 }}^\circ$.
{%- elif kind == "mirror" -%}
On a screen, with $y$ down, a line that you see run from the {{ runs }} heads towards {{ "positive" if show.s > 0 else "negative" }} $y$ as it goes to the right. Counted from the positive $x$ axis towards the positive $y$ axis, it is at ${{ show.s }}^\circ$. A mirror keeps the angle between an arrow and the line, and moves the arrow to the other side of it. So on the unit circle, $e_1$ goes from $0^\circ$ to ${{ show.double }}^\circ$, twice the angle of the line, and $e_2$ from $90^\circ$ to ${{ show.e2_at }}^\circ$.
{%- elif axis == "x" -%}
On a screen, with $y$ down, the point ${{ dist }}$ units above the origin is $({{ show.start | join(', ') }})$, and it slides to $({{ show.end | join(', ') }})$. A shear along $x$ moves a point by $k$ times its $y$, so $k \cdot {{ "(" ~ show.across ~ ")" if show.across < 0 else show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_1$ lies on the axis and stays where it is. $e_2$ has $y = 1$, so it lands on $(k, 1)$.
{%- else -%}
On a screen, with $y$ down, a point that you see go {{ toward }} moves towards {{ "positive" if show.move > 0 else "negative" }} $y$: the point $({{ show.start | join(', ') }})$ slides to $({{ show.end | join(', ') }})$. A shear along $y$ moves a point by $k$ times its $x$, so $k \cdot {{ show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_2$ lies on the axis and stays where it is. $e_1$ has $x = 1$, so it lands on $(1, k)$.
{%- endif %}

Half of the answer is the direction of $y$. On squared paper, with $y$ up, the same words describe another matrix:

$$
B' = {{ show.other_frame | tex }}
$$

If this checkpoint was harder than it should be, the practice problem for it is *Rotation, Scale, Shear, Mirror*.

## Next

Both steps of the pipeline as one matrix.
