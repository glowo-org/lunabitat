---
title: A colour-correction matrix
kind: answer
fields: [out, weights, value]
label_out: "The corrected colour of the raw pixel $({{ pure | join(', ') }})$, pure {{ colour }}, under $M = {{ M | tex }}$: red in the top box, green in the middle, blue at the bottom"
label_weights: "The weights of raw red, raw green and raw blue, from left to right, in the corrected {{ channel }} value"
label_value: "The corrected {{ channel }} value of the raw pixel $({{ raw | join(', ') }})$"
---
The red, green and blue pixels of a camera sensor each react to a wide band of light, and the three bands overlap: in red light, the green pixels react a little too. So raw colours look pale. To correct them, a camera multiplies every pixel by a **colour-correction matrix** $M$:

$$
\text{corrected colour} = M \cdot \text{raw colour}
$$

A colour is a column with red on top, green in the middle and blue at the bottom. Three entries instead of two change nothing: for a raw colour $x$, $Mx$ is still a combination of the columns, now three of them, $m_1$, $m_2$ and $m_3$:

$$
M x = x_1\,m_1 + x_2\,m_2 + x_3\,m_3
$$

## Your camera

$$
M = {{ M | tex }}
$$

![The two raw pixels of the task. The swatch is the colour, shown at full brightness, and the bars are its three numbers.](figure:your_pixels)

## Task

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

Give every number exactly as the matrix produces it, also when it is negative.

## Note

Question 1 needs no arithmetic: look closely at the raw pixel. For question 2, write out the {{ channel }} entry of $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$, and see where its three numbers are in $M$.
