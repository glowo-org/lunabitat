## From the win to the machine

There are two possibilities: machine A is the better one, or it is the worse one. Before the pull, both are equally likely, so each path starts with 0.5. You have seen a win, so only the two paths to a win are left:

$$
P(\text{A is better} \mid \text{A paid}) = \frac{0.5 \cdot {{ one.a }}}{0.5 \cdot {{ one.a }} + 0.5 \cdot {{ one.b }}} = \frac{ {{- one.x -}} }{ {{- one.paid -}} } = {{ one.good }} {{ one.good_value }}
$$

This is Bayes' rule: the path that you ask about, divided by all the paths to what you saw.

## From the machine to the next pull

![Two pulls of machine A. Width: how likely each possibility is. Colour: the pull pays. Scaled up to 1, the two coloured areas of the first pull are the widths of the next.](figure:two_pulls)

For the next pull there are two paths again, because you still do not know which machine it is. But they no longer start from 0.5 each. They start from what the first pull has left you, ${{ one.good }}$ and ${{ one.rest }}$:

$$
P(\text{A pays again} \mid \text{A paid}) = {{ one.good }} \cdot {{ one.a }} + {{ one.rest }} \cdot {{ one.b }} = {{ one.again }} {{ one.again_value }}
$$

Before the first pull, the probability of a win was {{ one.paid }}. Now it is higher. The win did not change the machine. It changed what you know about it.

The slip is to answer {{ one.a }}, as if the win had proved that this is the better machine. The worse machine pays too, so its path belongs in the sum.

## Next

One pull still leaves you in doubt. So you put in more coins.
