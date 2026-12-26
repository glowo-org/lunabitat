## Multiply in each weather, then add

![1,000 pedestrians, twice. Orange or purple: A misses them. Blue or purple: B misses them. Purple: both miss them. In the box on the right, each camera misses as many in total as on the left.](figure:apart_and_together)

In each weather alone the misses are independent, so there you may multiply. Of the 1,000 pedestrians, {{ two.in_fog }} cross in fog and {{ two.in_clear }} in clear air:

$$
\begin{aligned} \text{in fog:} \quad & {{ two.in_fog }} \cdot {{ two.qa }} \cdot {{ two.qb }} = {{ two.fog_both }} \\ \text{in clear air:} \quad & {{ two.in_clear }} \cdot {{ two.ra }} \cdot {{ two.rb }} = {{ two.clear_both }} \end{aligned}
$$

Together, that is {{ two.both }}{% if two.both != two.both_people %}, so {{ two.both_people }}{% endif %} of 1,000 pedestrians.

We say that the misses are independent **given the weather**, or **conditionally independent**. In fog, this means

$$
P(\text{both miss} \mid \text{fog}) = P(\text{A misses} \mid \text{fog}) \cdot P(\text{B misses} \mid \text{fog})
$$

and it is the same in clear air. The weather is a **common cause** of the misses. No camera acts on the other one, but the fog acts on both.

## Not in the other order

The slip is to add first and multiply at the end. That is what the engineer does. Of all pedestrians, A misses a share of ${{ two.f }} \cdot {{ two.qa }} + {{ two.c }} \cdot {{ two.ra }} = {{ two.a }}$, and B a share of ${{ two.f }} \cdot {{ two.qb }} + {{ two.c }} \cdot {{ two.rb }} = {{ two.b }}$. The short product of these two gives

$$
1000 \cdot {{ two.a }} \cdot {{ two.b }} = {{ two.naive }}
$$

That is far too few. The short product spreads the misses of each camera evenly over all pedestrians, as in the box on the right. But in fog, both cameras are bad at the same time. Both miss {{ two.both_people }} pedestrians, and {{ two.fog_people }} of these cross in fog.

## Next

So far you knew the weather. Now you cannot see it. All you know is that A has just missed somebody.
