## Does B miss the same share of both groups?

![Your pedestrians, twice. In each box, the left column holds those that A missed, and the right column those that A saw. In every column, the lower part shows the ones that B missed.](figure:log_and_level)

A missed {{ one.a }} pedestrians, and B missed {{ one.both }} of these too:

$$
P(\text{B misses} \mid \text{A misses}) = {{ one.given }} {{ one.given_is }}
$$

Of all {{ one.n }} pedestrians, B missed only {{ one.b }}, a share of ${{ one.all_b }} {{ one.all_b_is }}$. So among the people that A missed, B missed far more than its usual share. The misses are **not independent**.

If they were, B would have missed the same share of both groups, and so the same share of everybody. Of the {{ one.a }} pedestrians that A missed, B would have missed

$$
{{ one.a }} \cdot {{ one.all_b }} = {{ one.expected }}
$$

But in your log, there are {{ one.both }}. That is far too many for chance.

## When you may multiply

The product along a path is right for any two events:

$$
P(\text{both miss}) = P(\text{A misses}) \cdot P(\text{B misses} \mid \text{A misses})
$$

If the misses are independent, the miss of A tells you nothing about B. Only then is the last factor simply the share that B misses of everybody:

$$
P(\text{both miss}) = P(\text{A misses}) \cdot P(\text{B misses})
$$

Call this the **short product**. The opening used it: 10% of 10%. The slip is to use it for any two devices that do not influence each other. But "independent" asks for more. It means that a miss of A tells you nothing about B, and in your log it tells you a lot.

## Next

No cable runs from one camera to the other. So why do they miss the same people? Your log does not say. At another crossing, somebody has written down one more thing: the weather.
