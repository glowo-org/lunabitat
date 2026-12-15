## What the result shows

Cross the two edges that leave $A$:

$$
(B - A) \times (C - A) = ({{ show.e1 | join(', ') }}) \times ({{ show.e2 | join(', ') }}) = ({{ show.cross | join(', ') }})
$$

**Its length** is ${{ show.norm_tex }}$, the area of the parallelogram on the two edges. The triangle is half of that: ${{ show.area_tex }}$.

**Its direction** is perpendicular to the plane, on one side or the other, and only the camera can say which side is wanted. The arrow from the triangle to the camera is $E - A = ({{ show.to_camera | join(', ') }})$, and its dot product with the cross product is ${{ show.facing }}$. That is negative: the product points away from the camera, and $n$ is its opposite, scaled to length 1.

$$
n = \left({{ show.n_tex | join(', ') }}\right)
$$

The order of the letters $A$, $B$, $C$ decides nothing about the camera. On your triangle it gave the normal that faces away.

If this checkpoint cost you more than it should, the practice problem for it is *Normals, Areas and Lines Through Points*.

<!-- page -->

## One triangle, four answers

Checkpoint 3 measured the same triangle another way. The side from ${{ side[0] }}$ to ${{ side[1] }}$ has the length ${{ show.base_tex }}$, and the height onto it is ${{ show.h_tex }}$. Half the base times the height:

$$
\tfrac{1}{2} \cdot {{ show.base_tex }} \cdot {{ show.h_tex }} = {{ show.area_tex }}
$$

It is the area again, without a cross product. This is no accident. The length of $a \times b$ is the length of $a$ times the length of the part of $b$ that is orthogonal to $a$: the cross product ignores the part of $b$ along $a$, the very part the projection of checkpoint 3 picked out.

The four checkpoints did four things with the edges of one triangle. Combining two of them reached every point of its plane. A dot product gave the angle between two of them. Projecting one onto another split it into a part along and a part away. A cross product gave the one direction that no combination of them reaches, and the area between them.

A renderer puts these questions to every triangle of a mesh. The pair $s$, $t$ places a point on the triangle, and tells which colour of the texture belongs there. Whether the triangle's normal faces the camera decides if it is drawn at all, and the dot product of that normal with the direction of the light decides how bright it is.

## The block is done

With this gate accepted, the block *Vectors, dot products and projections* is behind you.

The next block is *Matrices as linear maps*, and it starts with *Where the Basis Lands*. Its first idea is checkpoint 1 of this gate, written another way: put the two edges side by side as the columns of a matrix, and $s\,(B - A) + t\,(C - A)$ is that matrix times the vector $(s, t)$.
