## Each piece has its own factor

Put $v_1$ and $v_2$ into the columns of a matrix $V$. Then $x_0 = V c$, so

$$
c = V^{-1} x_0 = {{ sh.Vinv | tex }} {{ x0 | tex }} = {{ sh.c | tex }}
$$

So $x_0 = {{ sh.mix }}$: a piece along $v_1$ and a piece along $v_2$. One frame multiplies the first piece by $\mu_1 = {{ sh.m1 }}$ and the second by $\mu_2 = {{ sh.m2 }}$, and it does nothing else to them.

![Left: from the origin to $x_0$, first its piece along $v_1$ (blue), then its piece along $v_2$ (orange). The thin lines are the lines of $v_1$ and $v_2$. Right: one frame later, the blue piece has been multiplied by ${{ sh.m1 }}$ and the orange piece by ${{ sh.m2 }}$.](figure:split_corner)

The next frame does the same again. After {{ n }} frames each piece has been multiplied {{ n }} times by its own eigenvalue:

$$
x_{ {{ n }} } = c_1 \mu_1^{ {{ n }} }\, v_1 + c_2 \mu_2^{ {{ n }} }\, v_2 = {{ sh.c1_br }} \cdot {{ sh.p1 }} {{ sh.v1 | tex }} + {{ sh.c2_br }} \cdot {{ sh.p2_br }} {{ sh.v2 | tex }} = {{ sh.ahead | tex }}
$$

You never needed the four numbers of $U$: its eigenvectors and eigenvalues say all that it does.

The piece along $v_1$ has been multiplied by ${{ sh.p1 }}$. {% if sh.p2 == 1 %}The other piece has not changed at all{% elif sh.p2 == -1 %}The other piece has only changed its sign{% else %}The other piece has been multiplied by ${{ sh.p2 }}$ only{% endif %}. So the piece along $v_1$ counts for more with every frame, and in the long run the direction of the corner comes as close as you like to the line of $v_1$, the eigenvector whose eigenvalue is largest in size.

The slip here is to read the coordinates off with dot products: $x_0 \cdot v_1 = {{ sh.by_dot[0] }}$ and $x_0 \cdot v_2 = {{ sh.by_dot[1] }}$. That is right only for a basis of unit vectors at a right angle. Yours are not at a right angle, since $v_1 \cdot v_2 = {{ sh.v1v2 }}$ and not 0, so the coordinates need $V^{-1}$.

If this checkpoint was harder than it should be, the practice problem for it is *Again and Again*.

## Next

A warp says how the patch changes. Whether the tracker can hold on to it depends on the picture inside.
