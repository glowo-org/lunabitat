{%- set t = tr -%}
## Each coordinate is multiplied by its own number

$F$ has the eigenvalues $1$ and ${{ t.d }}$. With a first entry 1, their eigenvectors are

$$
v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} \qquad v_2 = {{ t.v2 | tex }}
$$

Put them into the columns of $V$. Then $x_0 = Vc$, so the coordinates are

$$
c = V^{-1} x_0 = {{ t.Vinv | tex }} {{ track.x0 | tex }} = {{ t.c | tex }}
$$

One frame multiplies $v_1$ by $1$ and $v_2$ by ${{ t.d }}$. The next frame does the same again. So after {{ t.n }} frames:

$$
x_{ {{ t.n }} } = c_1 \cdot 1^{ {{ t.n }} }\, v_1 + c_2 \cdot {{ t.dn }}\, v_2 = {{ t.c[0] }} \begin{bmatrix} 1 \\ 0 \end{bmatrix} + {{ t.c2_br }} \cdot {{ t.dn_value }} {{ t.v2 | tex }} = {{ t.xn | tex }}
$$

In the form, `{{ t.xn_typed[0] }}` and `{{ t.xn_typed[1] }}` say the same.

![Your states, with the position to the right and the velocity upwards. $x_0$ is $c_1 v_1$ (blue) plus $c_2 v_2$ (orange). Every frame leaves the blue piece alone and multiplies the orange piece by ${{ t.d }}$, so the states (dots) move along the orange arrow, back to where it starts.](figure:split_state)

## Where it comes to rest

The piece along $v_1$ has the velocity 0 and never changes. The piece along $v_2$ fades away, because $\left({{ t.d }}\right)^n$ goes to 0 as $n$ grows. So only $c_1 v_1 = ({{ t.rest }}, 0)$ is left. The prediction slows down and comes to rest at the position $c_1 = {{ t.rest }}$:

![The position at every frame up to frame {{ t.n }}. Each step (orange) is ${{ t.d }}$ times the step before it. The blue line is the place where the object comes to rest.](figure:coasting)

So $c_1$ is more than a coordinate. It is the place where a coasting tracker goes on looking for its object, however long the detector stays blind.

## Not with dot products

The slip here is to read the coordinates off with dot products: $x_0 \cdot v_1 = {{ t.by_dot[0] }}$ and $x_0 \cdot v_2 = {{ t.by_dot[1] }}$. That works only when the basis vectors are at right angles and have the length 1. Yours are not at a right angle, since $v_1 \cdot v_2 = 1$ and not 0. So the coordinates need $V^{-1}$.

## Next

You followed one state. Next you find the matrix that does it for every state at once.
