## Two rulers, two winners

The hidden candidate was $c_3 = ({{ c3 | join(", ") }})$. {% if given == "distance" %}Multiply it with $q$ entry by entry, and you get the ${{ show.dot[2] }}$ you found without seeing it.{% else %}Subtract it from $q$ entry by entry, and the length of what is left is the ${{ show.dist[2] }}$ you found without seeing it.{% endif %} Now all three candidates can be measured:

- $c_1$: distance ${{ show.dist[0] }}$, cosine ${{ show.cos[0] }}$, dot product ${{ show.dot[0] }}$
- $c_2$: distance ${{ show.dist[1] }}$, cosine ${{ show.cos[1] }}$, dot product ${{ show.dot[1] }}$
- $c_3$: distance ${{ show.dist[2] }}$, cosine ${{ show.cos[2] }}$, dot product ${{ show.dot[2] }}$

Look at each candidate together with $q$, in the plane the two of them span:

![All three pairs at one scale. The dashed gap is the distance, written beside it; the arc marks the angle.](figure:three_planes)

By distance, the nearest is $c_{{ show.by_distance }}$. By cosine, it is $c_{{ show.by_cosine }}$. Neither ruler is wrong: they measure different things. The product you multiplied out for $c_3$ shows how the two are tied:

$$
\lVert q - c \rVert^2 = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, q \cdot c = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, \lVert q \rVert \, \lVert c \rVert \cos\theta
$$

This is the law of cosines, for the triangle in each panel: its sides are $q$, $c$ and the gap $q - c$. The distance mixes the angle with both lengths. So a candidate can be near because it points the right way, or because its length is about right. The cosine is the angle and nothing else: for $c_1$ it is ${{ show.cos1 }}$, an angle of ${{ show.angle }}^\circ$, however long $c_1$ is.

The bare dot product is a third ruler, and the worst of the three for this job. It equals $\lVert q \rVert \, \lVert c \rVert \cos\theta$, so it grows with the length of $c$: a long candidate at a wider angle beats a short one that points almost exactly along $q$. Here it would pick $c_{{ show.by_dot }}$, not $c_{{ show.by_cosine }}$.

## Take the length away

Now scale every vector to length 1: $\hat{a} = a / \lVert a \rVert$. Both lengths in the identity become 1, and it shrinks to

$$
\lVert \hat{q} - \hat{c} \rVert^2 = 2 - 2 \cos\theta
$$

The distance now depends on the cosine alone, and it goes down when the cosine goes up: the largest cosine gives the smallest distance.

![The same three pairs, every vector scaled to length 1, on the circle of radius 1. Each gap now depends only on the angle.](figure:unit_planes)

For your three candidates, the distances after scaling are ${{ show.unit_dist[0] }}$, ${{ show.unit_dist[1] }}$ and ${{ show.unit_dist[2] }}$, and $c_{{ show.by_cosine }}$ is the nearest by both rulers. Between vectors of length 1, there is only one ruler.

<!-- page -->

## Where vision uses this

**SIFT.** A SIFT descriptor counts the gradient directions around a keypoint: 16 small histograms of 8 directions each, 128 numbers in all. Look at what a change of contrast does to one of them:

![Left: one histogram of 8 directions. Middle: the histogram of the same patch with twice the contrast, every bar twice as tall. Right: either one scaled to length 1 (drawn larger): the two give the same bars.](figure:contrast)

When you raise the contrast of the photo, every gradient in the patch grows by the same factor. So every bar grows by that factor: the descriptor gets longer, and its direction stays the same. This is why SIFT scales each descriptor to length 1 before it stores it. Matchers then compare SIFT descriptors by Euclidean distance, and by the identity above, that is matching by angle.

**Embeddings.** A face network or CLIP turns a picture into a vector of a few hundred numbers. It is trained so that the direction of the vector says who or what is in the picture. FaceNet scales its embeddings to length 1 and compares them by distance; ArcFace and CLIP compare them by cosine. On vectors of length 1, the two give the same ranking.

**Search.** A nearest-neighbour index built for Euclidean distance also does cosine search, once the vectors are scaled to length 1. And when it reports a distance $d$ between two vectors of length 1, their cosine is $1 - d^2 / 2$: the same identity you used for $c_3$, with both lengths equal to 1.

**Template matching.** The normalised cross-correlation of `ncc-matching` is this cosine again. Subtract the mean from the window and from the template, read each one as one long vector, and the score is the cosine of the angle between the two. Scaling a vector does not change its direction, so a change of contrast does not change the score. Subtracting the mean does the same for a change of brightness.
