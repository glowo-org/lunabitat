## The cosine does not see the length

Your cosine similarity came from three dot products, $q \cdot c_1 = {{ show.dot[0] }}$, $q \cdot q = {{ show.q_norm2 }}$ and $c_1 \cdot c_1 = {{ show.norm2[0] }}$:

$$
\cos\theta = \frac{q \cdot c_1}{\lVert q \rVert \, \lVert c_1 \rVert} = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} } = {{ show.cos1 }}
$$

Now make $c_1$ {{ times_word }} as long: ${{ times }}c_1 = ({{ scaled | join(", ") }})$. It still points the same way.

![Your $q$ with $c_1$ (left) and with ${{ times }}c_1$ (right). Two arrows always lie in one flat plane, however many entries they have, and here that plane is laid on the page.](figure:doubled)

- The distance to $q$ goes from ${{ show.dist[0] }}$ to ${{ scaled_dist }}$.
- The dot product with $q$ goes from ${{ show.dot[0] }}$ to ${{ scaled_dot }}$.
- The cosine similarity stays ${{ show.cos1 }}$.

Why does it stay? The dot product becomes {{ times_word }} as large, but so does the length you divide by:

$$
\frac{ {{ times }} \cdot {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ times }} \cdot {{ show.norm[0] }} } = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} }
$$

So the cosine similarity compares the directions only. It is $1$ when the arrows point the same way, $0$ at a right angle (the dot product is then $0$ too), and $-1$ when they point opposite ways. The distance depends on the directions and on both lengths.

## Next

A matcher has several candidates to choose from. Which one is nearest, by each ruler?
