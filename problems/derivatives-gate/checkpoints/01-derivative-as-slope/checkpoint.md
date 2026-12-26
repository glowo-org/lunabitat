---
title: "Slope: three measurements"
kind: answer
skills: [derivative-as-slope]
fields: [slope, dw]
label_slope: "The slope of the loss at $w = {{ w0 }}$, with its sign"
label_dw: "The turn of $w$, with its sign, that makes the loss smaller by ${{ fall }}$"
---
The formula for the loss of a whole network is far too long to work with by hand. But you can measure the loss: set $w$, run the network on some examples, and take the mean of their losses. Your weight is at $w = {{ w0 }}$ now. Somebody has turned it a little down and a little up, and has measured the loss on the same examples each time:

$$
\begin{array}{r|ccc} w & {{ one.ws | join(' & ') }} \\ \hline \text{loss} & {{ one.losses | join(' & ') }} \end{array}
$$

![The three measurements.](figure:three_measurements)

Take the slope of the loss at $w = {{ w0 }}$ from the two measurements next to it, the ones at ${{ one.ws[0] }}$ and ${{ one.ws[2] }}$. For a small turn, treat the loss as a straight line with this slope.

## What to submit

- The slope of the loss at $w = {{ w0 }}$.
- The turn of $w$, from ${{ w0 }}$, that makes the loss smaller by ${{ fall }}$.

Give both with their signs.
