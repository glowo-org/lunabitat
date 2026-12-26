## Two paths to a win, at each machine

You still do not know which machine is which. So machine A has two paths to a win: it may be the better one, or it may be the worse one. The paths start from what your run has left you, ${{ two.good }}$ and ${{ two.rest }}$:

$$
P(\text{A pays} \mid \text{your run}) = {{ two.good }} \cdot {{ one.a }} + {{ two.rest }} \cdot {{ one.b }} = {{ two.tried }} {{ two.tried_value }}
$$

Machine B is the better one exactly when A is not. So its paths start from the same two numbers, the other way round:

$$
P(\text{B pays} \mid \text{your run}) = {{ two.rest }} \cdot {{ one.a }} + {{ two.good }} \cdot {{ one.b }} = {{ two.other }} {{ two.other_value }}
$$

![Your last coin in each machine. Width: how likely it is that this machine is the better or the worse one. Colour: the pull pays. The two coloured areas of a machine add up to the probability that it pays: more at machine {% if two.a_first %}A than at machine B{% else %}B than at machine A{% endif %}.](figure:last_coin)

So your last coin belongs in machine {% if two.a_first %}A{% else %}B{% endif %}.

The slip is to answer {{ one.paid }} for machine B, because you never pulled it. But one of the two is better, so what you saw at A also tells you about B.

In a multi-armed bandit the agent usually does not know such a thing, and a pull tells it only about the machine that it has pulled. So it must choose again and again: use the machine that looks best so far, or try one that it knows little about.

## Next

So far you chose yourself what you saw. Now somebody else chooses it for you.
