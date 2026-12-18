---
title: Less colour, same brightness
kind: answer
fields: [A, out]
label_A: "The matrix $A$ that acts on the RGB numbers of a pixel, keeps its luma and multiplies its two chroma coordinates by ${{ colour.show.s }}$, in the colour space with $P = {{ colour.P | tex }}$: entry by entry as you would write it on paper, a fraction as 1/2"
label_out: "$Ay$ for the pixel $y = ({{ colour.y | join(', ') }})$: red in the top box, green in the middle, blue at the bottom"
---
From checkpoint 1 you have your colour space and the matrix that leads into it:

$$
P = {{ colour.P | tex }} \qquad P^{-1} = {{ colour.show.T | tex }}
$$

## A change that is simple in the right basis

To train a network that does not depend on how strong the colours of a photo are, you show it every photo with stronger and with weaker colours. This is the saturation part of `ColorJitter` in torchvision. The brightness of each pixel must stay as it is.

In RGB this is hard to say: all three numbers of a pixel change, each in its own way. In luma and chroma it is one sentence. Keep the luma, and multiply both chroma coordinates by a factor $s$:

$$
\begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} \ \longmapsto\ \begin{bmatrix} c_1 \\ s\,c_2 \\ s\,c_3 \end{bmatrix} \qquad \text{the matrix} \quad D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & s & 0 \\ 0 & 0 & s \end{bmatrix}
$$

![One pixel with its chroma multiplied by five factors $s$, in YCoCg. With $s = 1$ nothing changes, and with $s = 0$ only the grey is left.](figure:saturation_strip)

A factor between 0 and 1 makes the colour paler, and a factor above 1 makes it stronger. A negative factor sends every colour to the opposite side of grey.

## Your pixels are in RGB

$D$ is simple, but you cannot apply it to an image. An image holds RGB numbers, and $D$ expects luma and chroma. So each pixel takes three steps:

1. convert its RGB numbers into luma and chroma;
2. apply $D$;
3. convert the result back into RGB.

Take the pixel $(7, 6, 1)$ of checkpoint 1 in YCoCg, with $s = 0$. Its coordinates are $(5, 3, 1)$. $D$ makes them $(5, 0, 0)$. Back in RGB that is $5\,p_1 = (5, 5, 5)$: the grey with the same luma.

Each step is a matrix, so the three steps together are one matrix. That one matrix acts on RGB numbers directly, and a program computes it once for the whole image.

## Task

Your factor is $s = {{ colour.show.s }}$, in your colour space.

![Your pixel $y$. The square shows its colour, and the bars are its three numbers.](figure:second_pixel)

1. Write the matrix $A$ that does the three steps at once: for every pixel with the RGB numbers $x$, the vector $Ax$ holds the RGB numbers of the pixel with the same luma and with both chroma coordinates multiplied by ${{ colour.show.s }}$.
2. Compute $Ay$ for the pixel $y = ({{ colour.y | join(", ") }})$.

## What to submit

- $A$, entry by entry as you would write it on paper: three rows of three boxes. Type a fraction as `1/2`.
- $Ay$: red in the top box, green in the middle, blue at the bottom.

Both must be exact.

## Note

Here is a test for your $A$. A grey pixel has no chroma, so nothing about it should change: $A$ must send $(1, 1, 1)$ to $(1, 1, 1)$. Think about what that says about the rows of $A$.
