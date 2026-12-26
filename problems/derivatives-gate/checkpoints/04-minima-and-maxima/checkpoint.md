---
title: "Minima and maxima: the best value of the weight"
kind: answer
skills: [minima-and-maxima]
fields: [valley, hump, Lbest]
label_valley: "The $w$ of the valley"
label_hump: "The $w$ of the hump"
label_Lbest: "The lowest loss of any $w$ in the narrow range, from ${{ narrow[0] }}$ to ${{ narrow[1] }}$ (upper field), and of any $w$ in the wide range, from ${{ wide[0] }}$ to ${{ wide[1] }}$ (lower field)"
---
Now take the loss on all the examples together. Somebody has measured it at many values of $w$, and has laid a smooth curve through the points:

$$
L(w) = {{ four.L }}
$$

When $w$ grows, this curve changes direction twice. In the **valley** it stops falling and begins to climb. On the **hump** it stops climbing and begins to fall.

But $w$ cannot take every value. To save memory, weights are often kept in a small number format, and such a format holds only the values of a certain range. For your $w$ there are two to choose from: the narrow range goes from ${{ narrow[0] }}$ to ${{ narrow[1] }}$, the wide one from ${{ wide[0] }}$ to ${{ wide[1] }}$, ends included.

![The two ranges. The orange line is where your weight is now.](figure:two_ranges)

What is the wide range worth?

## What to submit

- The $w$ of the valley, and the $w$ of the hump.
- The lowest loss of any $w$ in the narrow range (upper field), and of any $w$ in the wide range (lower field). Type the losses, not the weights.
