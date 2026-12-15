## What the result shows

The two sides that meet at ${{ angle_at }}$ are the arrows from ${{ angle_at }}$ to the other two vertices:

$$
{{ show.others[0] }} - {{ angle_at }} = ({{ show.u | join(', ') }}) \qquad {{ show.others[1] }} - {{ angle_at }} = ({{ show.v | join(', ') }})
$$

Their dot product is ${{ show.dot }}$, and dividing it by the two lengths gives the cosine:

$$
\cos\theta = {{ show.cos_tex }} \qquad \theta \approx {{ show.theta }}^\circ
$$

The sign of the dot product already said which kind of angle to expect: it is {{ "negative, so the angle is obtuse" if show.dot < 0 else "positive, so the angle is acute" }}.

Both arrows have to leave ${{ angle_at }}$. Go round the triangle instead, into ${{ angle_at }}$ along one side and out along the other, and one arrow is turned round: the dot product changes its sign, and what you measure is $180^\circ - \theta \approx {{ show.outside }}^\circ$, the angle outside the triangle.

If this checkpoint cost you more than it should, the practice problem for it is *Nearest by Distance, Nearest by Angle*.

## Next

The same triangle, and one of its heights.
