---
title: Onto two columns
kind: answer
fields: [P, p, e]
label_P: "The matrix $P$ that projects onto the plane of the columns of $A = {{ two.A | tex }}$: three rows of three boxes"
label_p: "The fitted patch $p = P\,b$ for $b = {{ two.b | tex }}$: the left pixel in the top box"
label_e: "The leftover $e = b - p$: the left pixel in the top box"
---
Now two patterns should go at once, $a_1$ and $a_2$: think of an overall brightness and the glow of a lamp. Put them side by side as the columns of a matrix $A$. A patch made of the two patterns and nothing else is a mix of them, $w_1\,a_1 + w_2\,a_2 = A\,w$.

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

![Your patterns $a_1$ (blue) and $a_2$ (orange), a piece of the plane of all their mixes (gray), and your patch $b$ (black), which is not in that plane. A dashed line drops from each tip to the floor.](figure:two_given)

The plane of all the mixes is called the **column space** of $A$. The fit takes the point of it nearest to $b$, the **fitted patch** $p = A\,w$, and leaves $e = b - p$. The normal equations $A^\top A\,w = A^\top b$ give the amounts $w$ for one patch.

Again you want one matrix $P$, made of the patterns alone, for which $P\,b$ is the fitted patch **for every $b$**. It is the projection matrix onto the plane of the columns.

## What to submit

- $P$: three rows of three boxes. You need not reduce the fractions: the form reads `12/16` and `3/4` as the same number.
- The fitted patch $p = P\,b$: the left pixel in the top box.
- The leftover $e = b - p$: the left pixel in the top box.

<!-- hints -->
Leave $b$ as a letter. What is $w$ then?

<!-- hint -->
The 1 over the determinant: can it wait until the end?
<!-- /hints -->

## Note

A check before you send: each pattern is already in the plane, so $P\,A$ must give $A$ back.
