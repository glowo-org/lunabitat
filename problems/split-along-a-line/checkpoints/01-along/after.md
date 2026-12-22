## The right angle decides it

![Your $v$ split along $d$: the shadow $p$ (purple) on the line, and the rest $r$ (green), at a right angle to it.{% if dim == 3 %} This is the flat plane that holds $v$ and $d$, laid on the page.{% endif %}{% if short_split %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:projected)

The shadow $p$ lies on the line, so it is some number $c$ times $d$. The right angle alone fixes that number: the rest $v - c\,d$ must have a dot product of 0 with $d$.

$$
(v - c\,d) \cdot d = v \cdot d - c\,(d \cdot d) = 0 \quad\Longrightarrow\quad c = \frac{v \cdot d}{d \cdot d}
$$

$$
p = \frac{v \cdot d}{d \cdot d}\, d
$$

With your vectors, $v \cdot d = {{ vd }}$ and $d \cdot d = {{ dd }}$, so

$$
p = {{ c_tex }} {{ d | tex }} = {{ proj | tex }}
$$

## $d \cdot d$, not $\lVert d \rVert$

A common slip is to divide by the length $\lVert d \rVert$ only once; $d \cdot d$ is $\lVert d \rVert^2$. To see that it must be the square, drag the tip of $d$ to $({{ half_d | join(', ') }})$, half as long, and then to $({{ minus_d | join(', ') }})$, past the origin.

![{% if dim == 2 %}Your $d$ (blue) and $v$ (orange){% else %}Two vectors of a plane, $d$ (blue) and $v$ (orange),{% endif %} to drag, and the shadow of $v$ on $d$ (purple). The number for its length has a minus sign when the shadow points against $d$.](figure:drag_widget)

The shadow does not move: it depends on the line, not on the arrow you chose on it. So half of $d$ must give the same $p$ as $d$. The top, $(v \cdot d)\, d$, has $d$ twice and becomes a quarter of what it was. The bottom must become a quarter too: $d \cdot d$ does, and $\lVert d \rVert$ only halves.

When $d$ has length 1, the fraction disappears: $p = (v \cdot d)\, d$. That is why vision code keeps its normals and directions at length 1.

## Next

$p$ is the part of $v$ along the line. Next comes the part away from it.
