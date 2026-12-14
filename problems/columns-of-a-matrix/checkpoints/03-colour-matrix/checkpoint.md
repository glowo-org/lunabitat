---
title: A colour-correction matrix
kind: answer
fields: [out, weights, value]
label_out: "The corrected colour of the raw pixel $({{ pure | join(', ') }})$, pure {{ colour }}, under $M = {{ M | tex }}$: red in the top box, green in the middle, blue at the bottom"
label_weights: "The weights of raw red, raw green and raw blue, from left to right, in the corrected {{ channel }} value"
label_value: "The corrected {{ channel }} value of the raw pixel $({{ raw | join(', ') }})$"
---
A camera sensor does not see colour the way a screen shows it. Its red, green and blue pixels each react to a wide band of light, and the three bands overlap. So when red light falls on the sensor, the green pixels also react a little.

![How strongly each kind of pixel reacts along the spectrum (a sketch, not measured data). At the dashed line the light is red: the red pixels react a lot, and the green pixels a little.](figure:sensor_bands)

Because of this overlap, raw colours look pale. To fix that, a camera passes every pixel through a **colour-correction matrix** $M$ with three rows and three columns:

$$
\text{corrected colour} = M \cdot \text{raw colour}
$$

A colour is a column with red on top, green in the middle and blue at the bottom, as in *Mixing Two Colours*. Three entries instead of two change nothing: $Mx$ is still a walk along the columns, now three of them. Call the columns $m_1$, $m_2$ and $m_3$:

$$
M x = x_1\,m_1 + x_2\,m_2 + x_3\,m_3
$$

## Your camera

$$
M = {{ M | tex }}
$$

The matrix of a real camera has entries such as $1.62$ and $-0.41$. Yours has whole numbers, so it corrects more strongly than a real one. You read it in exactly the same way.

## Task

Two raw pixels go through your camera:

![The two raw pixels of the task. The swatch is the colour, shown at full brightness, and the bars are its three numbers.](figure:your_pixels)

The corrected {{ channel }} value of any pixel is a weighted sum of its three raw values:

$$
\text{corrected {{ channel }}} = w_R \cdot \text{raw red} + w_G \cdot \text{raw green} + w_B \cdot \text{raw blue}
$$

1. The first pixel is pure {{ colour }}: $x = ({{ pure | join(", ") }})$. What is its corrected colour?
2. What are the weights $w_R$, $w_G$ and $w_B$ in the sum above?
3. The second pixel is $({{ raw | join(", ") }})$. What is its corrected {{ channel }} value?

## What to submit

- The corrected colour of pure {{ colour }}: red in the top box, green in the middle, blue at the bottom.
- The three weights in one row of boxes: $w_R$, $w_G$, $w_B$ from left to right.
- The corrected {{ channel }} value of $({{ raw | join(", ") }})$: one number.

Give every number exactly as the matrix produces it, also when it is negative. A camera limits its colours to what a screen can show only at a later stage.

## Note

You need no arithmetic for question 1: look closely at the raw pixel. For question 2, write out the {{ channel }} entry of $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$ and see where its three numbers are in $M$.
