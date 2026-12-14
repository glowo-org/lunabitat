---
title: "Inverse: from the output back to the source"
kind: answer
fields: [N, source]
label_N: "The matrix $N$, two rows and three columns, of the map that undoes the warp $G = {{ G | tex }}$: it sends a point $w$ of the output to $B w + s$ in the source, with $B$ in its first two columns and $s$ in its last. Entry by entry as you would write it on paper"
label_source: "The point of the source that $G$ sends to the output pixel $({{ pixel | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
The warp once more:

$$
G = {{ G | tex }}
$$

It sends the point $z$ of the source to $A z + t$ in the output, with $A$ in the first two columns of $G$ and $t$ in the last.

The loop that draws the output walks over the output's pixels, and for each one it needs the point of the source where the colour is read. So it works with the map that **undoes** the warp. That map has a matrix of the same shape as $G$, read the same way:

$$
N = \begin{bmatrix} B & s \end{bmatrix} \qquad \text{sends the point } w \text{ of the output to } \quad B w + s \quad \text{in the source}
$$

## What to submit

- $N$, entry by entry as you would write it on paper: the form shows two rows of three boxes.
- The point of the source that the warp sends to the output pixel $({{ pixel | join(", ") }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.
