---
title: None, One or a Line of Them
subject: linalg
rating: 1300
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, cross-product-lines, homography-dlt]
skills: [rank-nullspace, homogeneous-coordinates]
gist: "Rank and null space by hand: the reduced row echelon form of three image lines, bases of the null spaces of lines and of points in space, the right-hand side a singular system needs, and its whole solution set as one solution plus the null space."
composer: Fable 5.2
reviewer: Opus 5.5
---
Three lane markings should run together in one vanishing point. Three points measured in space should fix one plane. Four point matches should fix one homography. Behind each of these is a small system of linear equations, and before you write code to solve it, ask one question: **how many solutions are there?** None, exactly one, or a whole family?

Look at three equations in $x$ and $y$. Each one is a line, and a solution is a point on all three lines.

![Three equations in $x$ and $y$ are three lines. They can share one point, no point at all, or, when all three are the same line, every point of that line.](figure:three_cases)

So counting the equations does not answer the question. Three equations can say the same thing twice, and then they leave more freedom than you expect. Or they can contradict each other, and then nothing satisfies them. What counts is how many of the equations are **independent**, and elimination is the tool that finds out.

This problem is in the block on linear systems. You need the elimination of *Three Matches, One Affine Map*, and the pixels $(x, y, 1)$ and lines $(a, b, c)$ of *Normals, Areas and Lines Through Points*. It starts where *Undoing a Warp* stopped. That problem found a matrix that sends a vector to zero, so that no map leads back. It left two questions open: how much does such a matrix throw away, and what does that do to the solutions of a system of equations?

You do everything by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers. The numbers are whole numbers or fractions with small denominators. Keep the fractions as fractions. Pencil and paper are enough.

Vectors are columns, and a matrix acts on the vector to its right. A pixel is $(x, y)$ with $x$ to the right and $y$ down, as in an image. No answer depends on which way $y$ points.
