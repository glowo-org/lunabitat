---
title: Two lamps
kind: answer
fields: [a, b, t]
label_a: "The power $a$ of lamp U in $a\,u + b\,v = w$, for $u = {{ lu | tex }}$, $v = {{ lv | tex }}$ and $w = {{ w_tex }}$ (red, green, blue from top to bottom)"
label_b: "The power $b$ of lamp V"
label_t: "The {{ ch_t }} reading $t$ of the wall at those powers"
---
A camera pixel reads three numbers: how much red, green and blue light reaches it. That is a vector with three entries. From here on, red is on top, green in the middle and blue at the bottom.

Two coloured lamps, U and V, shine on a white wall in a dark room, and a camera looks at the wall. With only lamp U on, at power 1, the camera reads $u$. With only lamp V on, at power 1, it reads $v$. The numbers are in the raw units of the sensor:

$$
u = {{ lu | tex }} \qquad v = {{ lv | tex }}
$$

Light adds up, and a raw sensor reading grows in proportion to the light. So with lamp U at power $a$ and lamp V at power $b$, the camera reads the linear combination

$$
a\,u + b\,v
$$

A power can be more than 1 (at power 2 a lamp gives twice its light), but it cannot be negative. For example, two lamps that read $(4, 1, 0)$ and $(0, 2, 3)$, at powers 4 and 1, make the wall read $4\,(4, 1, 0) + (0, 2, 3) = (16, 6, 3)$.

## Task

You want the wall to read **{{ target[0] }} in {{ ch_1 }}** and **{{ target[1] }} in {{ ch_2 }}**. You do not choose the {{ ch_t }} reading: the powers decide it. Call it $t$:

$$
a\,u + b\,v = w = {{ w_tex }}
$$

![Your two lamps at power 1, and the two readings you want on the wall. The {{ ch_t }} reading $t$ is not given.](figure:your_lamps)

Find the powers $a$ and $b$, and the reading $t$.

## What to submit

$a$ (lamp U), $b$ (lamp V) and $t$ ({{ ch_t }}).

## How to get there

Three entries give three equations, one per channel, in the unknowns $a$, $b$ and $t$. Look at the {{ ch_1 }} equation and the {{ ch_2 }} equation: there is no $t$ in them. They are checkpoint 2 again. Solve them, and then the {{ ch_t }} equation gives you $t$.
