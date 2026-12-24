## The camera chooses the side

One cross product gives both answers. Cross the two edges that leave $A$, and call the result $c$:

$$
c = (B - A) \times (C - A) = ({{ show.e1 | join(', ') }}) \times ({{ show.e2 | join(', ') }}) = ({{ show.cross | join(', ') }})
$$

![Left: your triangle is half of the parallelogram on $B - A$ and $C - A$. Right: its plane, seen almost edge on, and the directions (not the lengths) of $c$, of $n$ and from $A$ to the camera $E$.](figure:normal_and_camera)

**The length of $c$** is the area of the parallelogram on the two edges, ${{ show.norm_tex }}$. The triangle is half of it, so its area is ${{ show.area_tex }}$.

**The direction of $c$** is at a right angle to the plane, but on which side? Compare it with the arrow from the triangle to the camera, ${E - A} = ({{ show.to_camera | join(', ') }})$. Their dot product is ${{ show.facing }}$. It is negative, so $c$ points away from the camera. Turn $c$ round and make its length 1:

$$
n = \left({{ show.n_tex | join(', ') }}\right)
$$

The slip here is to trust the order of the letters $A$, $B$, $C$. It says nothing about the camera, and on your triangle it gave the normal that faces away.

If this checkpoint was harder than it should be, the practice problem for it is *Normals, Areas and Lines Through Points*.

## The block is done

With this gate accepted, the block *Vectors, dot products and projections* is behind you.

The next block is *Matrices as linear maps*, and it starts with *Where the Basis Lands*. Its first idea is checkpoint 1 of this gate, written another way. Put the two edges side by side as the columns of a matrix: then ${s\,(B - A) + t\,(C - A)}$ is that matrix times the vector $(s, t)$.
