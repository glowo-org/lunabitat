## What the result shows

Cross the two edges that leave $A$, and call the result $c$:

$$
c = (B - A) \times (C - A) = ({{ show.e1 | join(', ') }}) \times ({{ show.e2 | join(', ') }}) = ({{ show.cross | join(', ') }})
$$

![Left: the triangle laid flat. It is half of the dashed parallelogram on the two edges that leave $A$. Right: your triangle and a gray patch of its plane, seen almost edge on, so that the two sides of the plane show. From the middle of the triangle, $c$ (purple, dashed) points to the side away from the camera, and $n$ (green) points to the camera's side. Both are drawn 2 units long, to show their directions only. The teal arrow points from $A$ towards the camera.](figure:normal_and_camera)

**The length of $c$** is ${{ show.norm_tex }}$. That is the area of the parallelogram on the two edges. The triangle is half of the parallelogram, so its area is ${{ show.area_tex }}$.

**The direction of $c$** is at a right angle to the plane. But which side of the plane? Only the camera can tell you which side you want. The arrow from the triangle to the camera is $E - A = ({{ show.to_camera | join(', ') }})$, and its dot product with $c$ is ${{ show.facing }}$. That is negative, so $c$ points away from the camera. The normal $n$ is the opposite of $c$, made length 1:

$$
n = \left({{ show.n_tex | join(', ') }}\right)
$$

The order of the letters $A$, $B$, $C$ tells you nothing about the camera. On your triangle, that order gave the normal that faces away.

If this checkpoint was harder than it should be, the practice problem for it is *Normals, Areas and Lines Through Points*.

<!-- page -->

## One triangle, four answers

![The side from ${{ side[0] }}$ to ${{ side[1] }}$ as the base (blue), and the height onto it (green), from checkpoint 3.](figure:base_and_height)

Checkpoint 3 measured the same triangle in another way. The side from ${{ side[0] }}$ to ${{ side[1] }}$ has the length ${{ show.base_tex }}$, and the height onto it is ${{ show.h_tex }}$. Half the base times the height:

$$
\tfrac{1}{2} \cdot {{ show.base_tex }} \cdot {{ show.h_tex }} = {{ show.area_tex }}
$$

It is the area again, without a cross product. This is no accident. The length of $a \times b$ is the length of $a$ times the length of the part of $b$ at a right angle to $a$. The cross product ignores the part of $b$ along $a$: the same part that the projection of checkpoint 3 took out.

The four checkpoints did four things with the edges of one triangle. Combining two edges reached every point of its plane. A dot product gave the angle between two of them. A projection split one edge into a part along another and a part away from it. A cross product gave the one direction that no combination of the edges reaches, and the area between them.

A renderer asks these questions about every triangle of a mesh. The pair $s$, $t$ places a point on the triangle, and tells which colour of the texture belongs there. Whether the triangle's normal faces the camera decides if the triangle is drawn at all. The dot product of that normal with the direction of the light decides how bright it is.

## The block is done

With this gate accepted, the block *Vectors, dot products and projections* is behind you.

The next block is *Matrices as linear maps*, and it starts with *Where the Basis Lands*. Its first idea is checkpoint 1 of this gate, written another way. Put the two edges side by side as the columns of a matrix: then $s\,(B - A) + t\,(C - A)$ is that matrix times the vector $(s, t)$.
