## What the result shows

$$
B = {{ B | tex }}
$$

Its columns are the places where the step sends $e_1$ and $e_2$: $\left({{ show.e1[1:-1] }}\right)$ and $\left({{ show.e2[1:-1] }}\right)$.

{% if kind == "turn" -%}
With $y$ down, an arrow that swings from the positive $x$ axis towards the positive $y$ axis is seen to move clockwise. Your turn is {{ sense }}, so it {{ "adds" if show.t > 0 else "takes" }} ${{ deg }}^\circ$ {{ "to" if show.t > 0 else "off" }} the angle of every arrow, counted that way: on the unit circle $e_1$ goes from $0^\circ$ to ${{ show.t }}^\circ$, and $e_2$ from $90^\circ$ to ${{ show.t_e2 }}^\circ$.
{%- elif kind == "mirror" -%}
With $y$ down, a line that you see run from the {{ runs }} heads towards {{ "positive" if show.s > 0 else "negative" }} $y$ on its way to the right: counted from the positive $x$ axis towards the positive $y$ axis, it is at ${{ show.s }}^\circ$. A mirror puts every arrow as far beyond the line as it was before it. On the unit circle $e_1$ goes from $0^\circ$ to ${{ show.double }}^\circ$, twice the angle of the line, and $e_2$ from $90^\circ$ to ${{ show.e2_at }}^\circ$.
{%- elif axis == "x" -%}
With $y$ down, the point ${{ dist }}$ units above the origin is $({{ show.start | join(', ') }})$, and it slides to $({{ show.end | join(', ') }})$. A point slides along $x$ by $k$ times its $y$, so $k \cdot {{ "(" ~ show.across ~ ")" if show.across < 0 else show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_1$ lies on the axis and stays where it is, and $e_2$, with $y = 1$, lands on $(k, 1)$.
{%- else -%}
With $y$ down, a point that you see go {{ toward }} moves towards {{ "positive" if show.move > 0 else "negative" }} $y$: the point $({{ show.start | join(', ') }})$ slides to $({{ show.end | join(', ') }})$. A point slides along $y$ by $k$ times its $x$, so $k \cdot {{ show.across }} = {{ show.move }}$ and $k = {{ show.k }}$. $e_2$ lies on the axis and stays where it is, and $e_1$, with $x = 1$, lands on $(1, k)$.
{%- endif %}

The direction of $y$ is half of the answer. Read on squared paper, with $y$ up, the same words describe another map:

$$
{{ show.other_frame | tex }}
$$

If this checkpoint cost you more than it should, the practice problem for it is *Rotation, Scale, Shear, Mirror*.

## Next

Both steps of the pipeline as one matrix.
