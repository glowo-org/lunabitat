---
title: Wait or take it
kind: answer
fields: [t, V, c0]
label_t: "The moment $t$, in seconds, at which the agent should take the pot"
label_V: "What the pot is worth at this moment, $V(t)$"
label_c0: "The other pot, into which {{ r }} coins per second fall as well: the smallest number of coins at the start with which the agent should take it at once"
---
In reinforcement learning, a program learns from rewards what to do. It is called an **agent**. An agent, too, must know when to stop waiting.

In a game, an agent stands in front of a pot with {{ c }} coins. Coins fall in all the time, {{ r }} per second. The agent may take the pot once, at any moment, and then the game is over.

It could wait forever. But for an agent, a reward usually counts less the later it comes. This is called **discounting**. Here, a coin that it takes after $t$ seconds is worth only $e^{-t/{{ n }}}$ times as much as a coin at the start. So the pot is worth

$$
V(t) = ({{ c }} + {{ r }}\,t)\,e^{-t/{{ n }}}
$$

![Left: the coins in the pot. Right: what one coin is worth.](figure:pot_and_coin)

## Another pot

Into another pot, {{ r }} coins per second fall as well, and a coin loses its worth in the same way. But this pot has more coins at the start. It has so many that waiting only makes it worth less: the agent should take it at once.

## What to submit

- The moment $t$ at which the first pot is worth the most.
- What it is worth then.
- The smallest number of coins at the start with which the agent should take the other pot at once.

<!-- hints -->
$V$ is a product: how steep at its highest?

<!-- hint -->
For the other pot: what do more coins at the start do to the best moment?
<!-- /hints -->
