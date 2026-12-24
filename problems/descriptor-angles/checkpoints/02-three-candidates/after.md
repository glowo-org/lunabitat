## The distance mixes in the lengths

By distance, the nearest candidate is $c_{{ show.by_distance }}$. By cosine, it is $c_{{ show.by_cosine }}$. The hidden one was $c_3 = ({{ c3 | join(", ") }})$.

![Your three pairs, each in the plane of its two arrows, all at one scale. The distance is written beside the dashed gap; the arc marks the angle.](figure:three_planes)

What you multiplied out for $c_3$ holds for every candidate $c$, and it shows why the two rulers disagree:

$$
\lVert q - c \rVert^2 = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, q \cdot c = \lVert q \rVert^2 + \lVert c \rVert^2 - 2\, \lVert q \rVert \, \lVert c \rVert \cos\theta
$$

The angle is only in the last term. Everything else is lengths. For your two winners:

$$
\lVert q - c_{{ show.by_distance }} \rVert^2 = {{ show.q_norm2 }} + {{ show.norm2[show.by_distance - 1] }} - 2 \cdot {{ show.dot[show.by_distance - 1] }} = {{ show.dist2[show.by_distance - 1] }}
$$

$$
\lVert q - c_{{ show.by_cosine }} \rVert^2 = {{ show.q_norm2 }} + {{ show.norm2[show.by_cosine - 1] }} - 2 \cdot {{ show.dot[show.by_cosine - 1] }} = {{ show.dist2[show.by_cosine - 1] }}
$$

$c_{{ show.by_cosine }}$ makes the smaller angle with $q$. If all the vectors had the same length, it would be the nearer one too: only the lengths make it lose.

A common slip is to rank by the bare dot product. It is $\lVert q \rVert \, \lVert c \rVert \cos\theta$, so a long candidate can win at a wider angle. Here it would pick $c_{{ show.by_dot }}$.

## Take the lengths away

Scale every vector to length 1: $\hat{q} = q / \lVert q \rVert$ and $\hat{c} = c / \lVert c \rVert$. Both lengths in the formula become 1:

$$
\lVert \hat{q} - \hat{c} \rVert^2 = 2 - 2 \cos\theta
$$

Now the largest cosine gives the smallest distance, and both rulers pick $c_{{ show.by_cosine }}$.

![The same three pairs, scaled to length 1. The number is the new distance.](figure:unit_planes)

SIFT does this. More contrast in a photo makes every entry of a raw descriptor larger by the same factor: another length, the same direction. So SIFT scales each descriptor to length 1, and then matching by distance is matching by angle.

Before you ask for the nearest descriptor, ask whether the lengths should count.
