## What your four numbers are

Your working held three dot products: $q \cdot q = {{ show.q_norm2 }}$, $c_1 \cdot c_1 = {{ show.norm2[0] }}$ and $q \cdot c_1 = {{ show.dot[0] }}$. All four answers came from them:

$$
\lVert q - c_1 \rVert = {{ show.dist[0] }} \qquad \frac{q \cdot c_1}{\lVert q \rVert \, \lVert c_1 \rVert} = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} } = {{ show.cos1 }}
$$

Two vectors always lie in one flat plane through the origin, however many entries they have. Inside that plane, $q$ and $c_1$ are just two arrows, like $u$ and $v$ of the small example, with their true lengths and the true angle between them:

![Your $q$ and $c_1$ in the plane they span. Each length is written beside its arrow, the distance beside the dashed gap between the tips; $\theta$ is the angle whose cosine you found.](figure:your_plane)

**The distance asks how far apart the two tips are.** Everything about the pair goes into it: both directions and both lengths.

**The cosine asks about the directions only.** Read its formula like this:

$$
\frac{q}{\lVert q \rVert} \cdot \frac{c_1}{\lVert c_1 \rVert}
$$

First each vector is scaled to length 1. Then you take the dot product of what is left. This division is what makes the cosine useful. The bare dot product $q \cdot c_1 = {{ show.dot[0] }}$ means little on its own: it is large when the two vectors point the same way, and it is just as large when they only half agree and one of them is long.

## Same direction, {{ times_word }} as long

Look at ${{ times }}c_1 = ({{ scaled | join(", ") }})$, a candidate that points exactly where $c_1$ points and is {{ times_word }} as long:

![Left: $q$ and $c_1$. Right: $q$ and ${{ times }}c_1$ (the wide pale arrow), which lies along $c_1$. The angle $\theta$ is the same in both; the gap to the tip of $q$ is not.](figure:doubled)

- The dot product with $q$ goes from ${{ show.dot[0] }}$ to ${{ scaled_dot }}$: {{ times_word }} as much.
- The distance to $q$ goes from ${{ show.dist[0] }}$ to ${{ scaled_dist }}$.
- The cosine similarity stays ${{ show.cos1 }}$.

## Try it

Here are two arrows to drag, $q$ and $c$, in the plane. Under the picture you can read their dot product and the angle between them.

![Drag the tip of $c$ outward along its own line: the dot product grows, the angle stays. Then turn $c$ until it makes a right angle with $q$: the dot product is $0$, however long the arrows are.](figure:drag_pair)

## Next

A matcher never looks at only one candidate. It gets several, and it has to say which one is nearest, with a ruler of its choice. The next checkpoint gives you three candidates for the same $q$, and both rulers. One of the three comes without its entries: you only get two numbers about it, and they are enough.
