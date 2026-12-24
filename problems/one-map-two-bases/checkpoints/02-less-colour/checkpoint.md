---
title: Less colour, same brightness
kind: answer
fields: [A, out]
label_A: "The matrix $A$ that acts on the RGB numbers of a pixel, keeps its luma and multiplies its two chroma coordinates by ${{ colour.show.s }}$, in the colour space with $P = {{ colour.P | tex }}$: entry by entry as you would write it on paper, a fraction as 1/2"
label_out: "$Ay$ for the pixel $y = ({{ colour.y | join(', ') }})$: red in the top box, green in the middle, blue at the bottom"
---
To train a network that does not depend on how strong the colours of a photo are, you show it every photo with weaker and with stronger colours. The brightness of each pixel must stay as it is.

In RGB this is hard to say: all three numbers of a pixel change, each in its own way. In luma and chroma it is one sentence: keep the luma, and multiply both chroma coordinates by a factor $s$. As a matrix:

$$
D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & s & 0 \\ 0 & 0 & s \end{bmatrix}
$$

![One pixel with its chroma multiplied by five factors $s$. With $s = 1$ nothing changes, and with $s = 0$ only the grey is left.](figure:saturation_strip)

{% if colour.show.s_negative %}A negative factor sends every colour to the opposite side of grey.{% endif %}

But $D$ expects luma and chroma, and an image holds RGB numbers. So each pixel has to be converted into luma and chroma, changed by $D$, and converted back into RGB. Each of these steps is a matrix, so one matrix can do all three, and a program computes it once for the whole image.

## Your factor

Your factor is $s = {{ colour.show.s }}$, in your colour space of checkpoint 1:

$$
P = {{ colour.P | tex }} \qquad P^{-1} = {{ colour.show.T | tex }}
$$

## Task

1. Write the matrix $A$ that does the three steps at once: for every pixel with the RGB numbers $x$, the vector $Ax$ holds the RGB numbers of the pixel with the same luma and with both chroma coordinates multiplied by ${{ colour.show.s }}$.
2. Compute $Ay$ for the pixel $y = ({{ colour.y | join(", ") }})$.

## What to submit

- $A$, entry by entry as you would write it on paper: three rows of three boxes. Type a fraction as `1/2`.
- $Ay$: red in the top box, green in the middle, blue at the bottom.

Both must be exact.

<!-- hints -->
Which matrix meets the pixel first?
<!-- /hints -->

## Note

You can test your $A$. A grey pixel has no chroma, so nothing about it should change: $A$ must send $(1, 1, 1)$ to $(1, 1, 1)$.
