---
title: "Differentiation rules: a score divided by a length"
kind: answer
skills: [differentiation-rules]
fields: [parts]
label_parts: "The slope of $z$ at $w = {{ w0 }}$ if only the top changed with $w$ (upper field), and if only the length changed with $w$ (lower field), each with its sign"
---
Your weight goes into a **score** $z$, a number that the network works out for one example. One other weight goes in beside it, $m$, and that one is frozen. Each of the two multiplies a **feature**, a number that the layers before have found for this example.

Large weights alone can make a score large. To stop this, some networks divide it by the length of the weights:

$$
z = \frac{x_1 w + x_2 m}{\sqrt{w^2 + m^2}}
$$

For your example, the features are $x_1 = {{ x1 }}$ and $x_2 = {{ x2 }}$. The weights are $w = {{ w0 }}$ and $m = {{ m }}$.

![Two features, two weights, one score. The thick line is the weight that you can turn.](figure:one_score)

When you turn $w$, two things in this formula change: the top, and the length at the bottom. What does each of them do to the score?

## What to submit

Two slopes, both at $w = {{ w0 }}$ and with their signs:

- the slope that $z$ would have if only the top changed with $w$, and the length stayed as it is now (upper field);
- the slope that $z$ would have if only the length changed with $w$, and the top stayed as it is now (lower field).
