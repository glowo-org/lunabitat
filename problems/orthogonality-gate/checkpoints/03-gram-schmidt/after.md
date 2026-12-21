## What the result shows

**Cut $a_1$ to length 1.** Its length is $\sqrt{ {{ k3.sq1 }} } = \sqrt{ {{ k3.n1 }} } = {{ k3.t11 }}$, so

$$
q_1 = {{ k3.q1 | tex }}
$$

**Take away from $a_2$ its part along $q_1$.** The dot product is $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.t12 }}$, and what is left is

$$
u_2 = a_2 {{ k3.less }} = {{ k3.u2 | tex }}
$$

**Cut what is left to length 1.** Its length is $\sqrt{ {{ k3.sq2 }} } = \sqrt{ {{ k3.n2 }} } = {{ k3.t22 }}$, so

$$
q_2 = {{ k3.q2 | tex }}
$$

![Left: your $a_2$ split. The purple bar on the line of $a_1$ is its part along $q_1$, and the green arrow $u_2$ is what is left. Right: the three columns of your rotation, much larger, seen from the same side.](figure:frame_made)

**The third column** is the cross product of the first two, in this order:

$$
q_1 \times q_2 = {{ k3.q3 | tex }} \qquad R = {{ k3.R | tex }}
$$

Look at the last entry of that third column, ${{ k3.q3[2] }}$. The third column is the normal of the marker's face, in camera coordinates, and the camera looks along $+z$. A negative $z$ entry means that the face is turned back towards the camera's side. For a marker near the middle of the image it has to be negative, or the camera would see the back of the sheet.

## What $T$ kept

The process met three numbers on the way, and they are the entries of $T$:

![$A = QT$ with your numbers.](figure:factor_found)

$T$ shows what the noise did to the square. On its diagonal are two lengths: ${{ k3.t11 }}$ for the first edge, and ${{ k3.t22 }}$ for what was left of the second. For a perfect square they would be equal. Above the diagonal is ${{ k3.t12 }}$, the part of the second edge that runs along the first. For a perfect square it would be 0.

$R$ keeps none of this. It is an exact rotation, whatever the two raw vectors were. But the two vectors were not treated alike: $a_1$ kept its direction, and $a_2$ was bent.

One more thing ties this checkpoint to the first two. The first two entries of $a_1$ and of $a_2$ are $({{ k3.seen[0] | join(", ") }})$ and $({{ k3.seen[1] | join(", ") }})$: the part of each edge that the camera sees, without the depth. Compare them with $e_1 = ({{ e1 | join(", ") }})$ and $e_2 = ({{ e2 | join(", ") }})$ of the image. They point roughly the same way. Only roughly: the comparison is good for a marker that is far away and near the middle of the image, and your two vectors are noisy.

If this checkpoint was harder than it should be, the practice problem for it is *Six Numbers, One Rotation*.

## Next

The rotation says how the marker is turned. With one more vector, it also says where the camera stands.
