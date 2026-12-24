## Both arrows leave ${{ angle_at }}$

![Your triangle laid flat on the page. Left: both arrows leave ${{ angle_at }}$. Right: one of them goes into ${{ angle_at }}$, and the angle between them is outside the triangle.](figure:angle_inside_outside)

The angle $\theta$ at ${{ angle_at }}$ is the angle between the arrows from ${{ angle_at }}$ to the other two vertices:

$$
{{ show.others[0] }} - {{ angle_at }} = ({{ show.u | join(', ') }}) \qquad {{ show.others[1] }} - {{ angle_at }} = ({{ show.v | join(', ') }})
$$

Their dot product is ${{ show.dot }}$. Divide it by the two lengths, and you get the cosine of the angle:

$$
\cos\theta = {{ show.cos_tex }} \qquad \theta \approx {{ show.theta }}^\circ
$$

The slip here is to go round the triangle: into ${{ angle_at }}$ along one side, and out along the other. That turns one arrow round, so the dot product changes its sign. You get $180^\circ - \theta \approx {{ show.outside }}^\circ$, the angle outside the triangle.

If this checkpoint was harder than it should be, the practice problem for it is *Nearest by Distance, Nearest by Angle*.

## Next

The same triangle, and one of its heights.
