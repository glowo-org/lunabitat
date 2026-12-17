---
title: "Inverse: from the output back to the source"
kind: answer
skills: [matrix-inverse]
fields: [N, source]
label_N: "The matrix $N$, two rows and three columns, of the map that undoes the warp $G = {{ G | tex }}$: it sends a point $w$ of the output to $B w + s$ in the source, with $B$ in its first two columns and $s$ in its last. Entry by entry as you would write it on paper"
label_source: "The point of the source that $G$ sends to the output pixel $({{ pixel | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
The warp once more:

$$
G = {{ G | tex }}
$$

It sends the point $z$ of the source to $A z + t$ in the output, with $A$ in the first two columns of $G$ and $t$ in the last.

To draw the output image, a loop goes over the pixels of the output. For each pixel it needs the point of the source where it reads the colour. So it works with the map that **undoes** the warp. That map has a matrix of the same shape as $G$, read the same way:

$$
N = \begin{bmatrix} B & s \end{bmatrix} \qquad \text{sends the point } w \text{ of the output to } \quad B w + s \quad \text{in the source}
$$

![The output image: where the three matches of checkpoint 1 landed (green, 1′ to 3′), and the pixel $w = ({{ pixel | join(", ") }})$.](figure:your_pixel)

## What to submit

- $N$, entry by entry as you would write it on paper: the form shows two rows of three boxes.
- The point of the source that the warp sends to the output pixel $w = ({{ pixel | join(", ") }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.
