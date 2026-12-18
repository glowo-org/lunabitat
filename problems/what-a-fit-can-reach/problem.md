---
title: What a Fit Can Reach
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, least-squares]
similar: [best-fit-by-hand, split-along-a-line, straighten-a-frame, ncc-matching, ransac-line, laplacian-sharpness]
skills: [projection-matrix, qr-least-squares]
gist: "A least-squares fit as a projection, by hand: the matrix that projects a three-pixel patch onto one pattern and what it leaves, the projection onto the plane of two patterns with the fitted patch and the leftover, the same fit through Gram-Schmidt's Q and R (R w = Q^T b), and the leverages of four edge points with what a slip of the far one does to the fitted line."
composer: Fable 5.2
reviewer: Opus 5.5
---
A matcher compares a patch of one photo with a patch of another. Before it does, it removes from each patch what should not count. The best-known step is to subtract the mean brightness of the patch, so that a patch which is only brighter overall still matches. *Template Matching by ZNCC* starts like this.

Subtracting the mean looks like plain arithmetic. It is also a fit. In *The Line Nobody Is On* the mean was the one number closest to all the pixels, the simplest least-squares fit there is. What the subtraction keeps is the leftover of that fit.

That problem looked at a fit from the side of the unknowns: a gain, a slope, an intercept. This problem looks at the same fit from the other side. Forget the unknowns for a moment and ask where the **fitted values** can be.

![A fit with two columns, drawn in space. Every mix of the columns $a_1$ and $a_2$ lies in the gray plane. The measured vector $b$ does not. The fit can only reach the plane, so it takes the point $p$ of the plane nearest to $b$. The leftover $e$ leaves the plane at a right angle.](figure:reach)

Look at the picture. The fitted values are $A\,w$, a mix of the columns of $A$. Whatever the unknowns $w$ are, such a mix stays in the plane of the columns. That plane is all the fit can reach. The measurements $b$ are almost never in it, because of noise. So least squares takes the point of the plane nearest to $b$: it drops a perpendicular from $b$ onto the plane.

Dropping a perpendicular is a **projection**, and one matrix does it:

$$
p = P\,b
$$

In this problem you build that matrix and use it. You will see that $P$ is made from the columns alone. It depends on where you measured, not on what you measured. That one fact explains more about fits than it seems to.

You need the fit with one unknown and the normal equations from *The Line Nobody Is On*, the projection onto a direction from *Along the Line and Away from It*, the inverse of a $2 \times 2$ matrix from *Undoing a Warp*, and Gram–Schmidt with its triangular factor from *Six Numbers, One Rotation*.

These conventions hold for the whole problem:

- A **patch** is three pixels in a row. It is written as a vector with three entries, the left pixel on top, so it can be drawn as an arrow in space.
- A brightness is measured from a middle gray. A positive number is brighter than that gray, a negative number darker.
- A **leftover** is the measured value minus the fitted one, in that order, as in *The Line Nobody Is On*. Books and libraries call it a **residual**.
- A point of an image is $(x, y)$, with $x$ to the right and $y$ **down**.
- Vectors are columns.

You do everything by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers. The data are whole numbers, and every answer is a whole number or a fraction. Keep the fractions as fractions, and type them as fractions too, such as `-5/16`. A box also takes a sum such as `1/3 + 1/14`. Pencil and paper are enough.
