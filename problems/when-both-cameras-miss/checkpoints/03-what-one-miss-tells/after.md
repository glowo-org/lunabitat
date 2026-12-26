## From A to the weather, and from the weather to B

![Left: all pedestrians, with those that A misses in orange. Right: only the orange ones, in a box of their own, with those that B misses too in purple.](figure:one_miss)

Two paths lead to a miss of A, one through fog and one through clear air. Bayes' rule says how likely the fog is now:

$$
P(\text{fog} \mid \text{A misses}) = \frac{ {{- two.f }} \cdot {{ two.qa -}} }{ {{- two.f }} \cdot {{ two.qa }} + {{ two.c }} \cdot {{ two.ra -}} } = \frac{ {{- three.path_fog -}} }{ {{- two.a -}} } = {{ three.fog }} {{ three.fog_is }}
$$

Before the miss, this probability was {{ two.f }}. Now to camera B. In each weather the misses are independent, so B still misses {{ b_fog }}% in fog and {{ b_clear }}% in clear air. But its two paths start from the new numbers, ${{ three.fog }}$ and ${{ three.not_fog }}$:

$$
P(\text{B misses} \mid \text{A misses}) = {{ three.fog }} \cdot {{ two.qb }} + {{ three.not_fog }} \cdot {{ two.rb }} = {{ three.next }} {{ three.next_is }}
$$

Without the miss of A, it was {{ two.b }}. The slip is to keep this number, because no signal has gone from A to B. But the miss of A has told you something about the weather, and the weather matters for B.

## Once you know the weather

Now suppose that somebody calls you from the crossing and says that there is fog. Then B misses this person with probability {{ two.qb }}, whatever A has done. The call has told you everything about B that the miss of A could tell you.

Fog makes both cameras worse. So **as long as you do not know the weather, one miss makes the other more likely. Once you know it, the misses are independent.** It was the same in *Which Machine Pays?*: a win made the next win more likely only because you did not know whether machine A was the better one.

## Next

These two cameras fail together. What should stand beside a camera, so that fewer people are missed?
