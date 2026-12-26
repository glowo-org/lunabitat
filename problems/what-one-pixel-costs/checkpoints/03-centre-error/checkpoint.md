---
title: How far the centre is off
kind: answer
fields: [rate, x1]
label_rate: "At $t = {{ time }}$, how many pixels per frame the distance between the centres grows"
label_x1: "The slide $x$, in pixels, at which the distance grows by ${{ show.share }}$ of a pixel for each further pixel of the slide"
---
This time the box was not drawn well: its centre is {{ y }} pixels {{ show.off }} the centre of the object. Then the object slides straight to the {{ side }}, {{ speed }} pixels per frame. After $t$ frames it has moved $x = {{ speed }}\,t$ pixels.

![The two centres at $t = {{ time }}$, and the path of the object's centre since frame 0.](figure:two_centres)

By Pythagoras, the distance between the centres is

$$
d = \sqrt{x^2 + {{ y }}^2}
$$

Here one formula stands inside another one. There is a rule for this too. When $d$ depends on $q$, and $q$ depends on $x$, **the slopes multiply**. Say $q$ grows by 5 for each 1 of $x$, and $d$ grows by 4 for each 1 of $q$. Then $d$ grows by $4 \cdot 5 = 20$ for each 1 of $x$.

Two more things that you need: a root is a power, $\sqrt{q} = q^{1/2}$, and the slope of a sum is the sum of the slopes.

## What to submit

- At $t = {{ time }}$: how many pixels per frame the distance grows.
- The slide $x$ at which the distance grows by ${{ show.share }}$ of a pixel for each further pixel of the slide.

<!-- hints -->
Which part of this $d$ is the $q$?

<!-- hint -->
Per frame: how fast does $x$ itself grow?
<!-- /hints -->
