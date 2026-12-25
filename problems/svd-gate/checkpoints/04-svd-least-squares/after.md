## The flow that the window hardly notices

$\lVert B\,d \rVert^2 = d^\top (B^\top B)\, d$, and on unit flows this form is smallest along the eigenvector of the smallest eigenvalue:

$$
B^\top B = {{ k4.H | tex }} \qquad {{ k4.poly }} = {{ k4.factored }}
$$

The smallest eigenvalue is ${{ k4.m2 }}$, and its eigenvector solves $(B^\top B - {{ k4.m2 }} I)\,d = 0$:

$$
{{ k4.shift | tex }} d = 0 \qquad d = {{ k4.d }} \qquad B\,d = {{ k4.miss }}
$$

![The three gradients of your second window from one point. An orange dot is the shadow of a gradient on the line of $d$, the reading of that pixel. The blue line is the direction that the window reads strongest.](figure:read_least)

The squares of the three readings add up to ${{ k4.m2 }}$, so $\lVert B\,d \rVert = {{ k4.s2 }}{{ k4.s2_dec }}$. That is the smallest singular value of $B$, and $d$ is the right singular vector that belongs to it. The flow that this window reads strongest is read with $\sigma_1(B) = {{ k4.s1 }}{{ k4.s1_dec }}$.

Taken together, your gradients reach much further along the blue line than across it. So this window is nearly a window on an edge, and $d$ runs along that edge. If the gradients lay exactly on one line, $B\,d$ would be 0, and $d$ would span the null space. With noise, only the zero vector is left in the null space, and the unit vector with the smallest $\lVert B\,d \rVert$ takes its place. Vision often solves a system $M\,x \approx 0$ of measured numbers in this way.

The slip here is to turn one gradient by a right angle, say that of pixel {{ k4.top }}, and to take the unit flow along $({{ k4.across | join(', ') }})$. Pixel {{ k4.top }} reads 0 for it. But the squares of the three readings add up to ${{ k4.across_sum }}{{ k4.across_dec }}$, more than ${{ k4.m2 }}$: all three pixels count, not one.

If this checkpoint was harder than it should be, the practice problem for it is *Lines That Almost Meet*.

## Next

How far can the tracker trust what this window says?
