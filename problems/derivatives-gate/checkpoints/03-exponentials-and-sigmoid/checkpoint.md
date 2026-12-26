---
title: "Exponentials and the sigmoid: one example"
kind: answer
skills: [exponentials-and-sigmoid]
fields: [dL, dw]
label_dL: "The slope of the loss with respect to $w$, with its sign, while $p = {{ three.p }}$"
label_dw: "The turn of $w$, with its sign, that takes $p$ from ${{ three.p }}$ to ${{ three.q }}$"
---
Many networks do not divide the score by anything. Take one of those. It says yes or no about each example, and $w$ goes into the score in the simplest way:

$$
z = x\,w + b \qquad\qquad p = \frac{1}{1 + e^{-z}}
$$

$x$ is the feature that $w$ multiplies. Everything else in the score is frozen, and $b$ stands for all of it. $p$ is the probability that the network gives to the answer "yes".

Take another example. Its feature is $x = {{ x }}$. The network gives $p = {{ three.p }}$, but the right answer is "{{ answer }}". So its loss is the log-loss ${{ three.loss }}$.

![The probability of "yes" for your example: now, and where it should be.](figure:now_and_goal)

How fast does this loss change with $w$? And how far would you have to turn $w$ until $p$ is ${{ three.q }}$?

## What to submit

- The slope of the loss with respect to $w$, where $w$ is now.
- The turn of $w$ that takes $p$ from ${{ three.p }}$ to ${{ three.q }}$.

Give both with their signs.
