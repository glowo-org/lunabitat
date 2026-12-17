## What the result shows

![Your triangle laid flat on the page. Left: both arrows leave ${{ angle_at }}$, and $\theta$ is the angle between them, inside the triangle. Right: into ${{ angle_at }}$ along one side, then out along the other. Now the angle between the arrows is the one outside, $180^\circ - \theta$.](figure:angle_inside_outside)

Look at the left picture. The two sides that meet at ${{ angle_at }}$ are the arrows from ${{ angle_at }}$ to the other two vertices:

$$
{{ show.others[0] }} - {{ angle_at }} = ({{ show.u | join(', ') }}) \qquad {{ show.others[1] }} - {{ angle_at }} = ({{ show.v | join(', ') }})
$$

Their dot product is ${{ show.dot }}$. Divide it by the two lengths, and you get the cosine of the angle:

$$
\cos\theta = {{ show.cos_tex }} \qquad \theta \approx {{ show.theta }}^\circ
$$

The sign of the dot product told you early what kind of angle to expect: it is {{ "negative, so the angle is obtuse" if show.dot < 0 else "positive, so the angle is acute" }}.

Now the right picture. Both arrows must leave ${{ angle_at }}$. If you go round the triangle instead, into ${{ angle_at }}$ along one side and out along the other, one arrow is turned round. The dot product changes its sign, and you measure $180^\circ - \theta \approx {{ show.outside }}^\circ$, the angle outside the triangle.

If this checkpoint was harder than it should be, the practice problem for it is *Nearest by Distance, Nearest by Angle*.

## Next

The same triangle, and one of its heights.
