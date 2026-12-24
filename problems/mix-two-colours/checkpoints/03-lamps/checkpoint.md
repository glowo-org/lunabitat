---
title: Two lamps
kind: answer
fields: [a, b, t]
label_a: "The power $a$ of lamp U in $a\,u + b\,v = w$, for $u = {{ lu | tex }}$, $v = {{ lv | tex }}$ and $w = {{ w_tex }}$ (red, green, blue from top to bottom)"
label_b: "The power $b$ of lamp V"
label_t: "The {{ ch_t }} reading $t$ of the wall at those powers"
---
A colour is a vector with three entries: red on top, green in the middle and blue at the bottom.

Two coloured lamps, U and V, shine on a white wall in a dark room, and a camera looks at the wall. With only lamp U on, at power 1, the camera reads $u$. With only lamp V on, at power 1, it reads $v$:

$$
u = {{ lu | tex }} \qquad v = {{ lv | tex }}
$$

Light adds up, and the camera's numbers grow in proportion to the light. So with lamp U at power $a$ and lamp V at power $b$, the camera reads the linear combination

$$
a\,u + b\,v
$$

A power can be any number from 0 up: at power 2 a lamp gives twice its light, at power 0.5 half of it.

## Task

You want the wall to read **{{ target[0] }} in {{ ch_1 }}** and **{{ target[1] }} in {{ ch_2 }}**. You do not choose the {{ ch_t }} reading: the powers decide it. Call it $t$:

$$
a\,u + b\,v = w = {{ w_tex }}
$$

![Your two lamps at power 1, and the two readings you want on the wall. The {{ ch_t }} reading $t$ is not given.](figure:your_lamps)

Find the powers $a$ and $b$, and the reading $t$.

## What to submit

$a$ (lamp U), $b$ (lamp V) and $t$ ({{ ch_t }}).

## Note

Each channel gives one equation. There is no $t$ in the {{ ch_1 }} and {{ ch_2 }} equations.
