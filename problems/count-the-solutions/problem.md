---
title: None, One or a Line of Them
subject: linalg
rating: 1300
tags: [linear-algebra, geometry]
similar: [eliminate-by-hand, cross-product-lines, homography-dlt]
skills: [rank-nullspace, homogeneous-coordinates]
assumes: [homogeneous-coordinates]
gist: "Rank and null space by hand: the reduced row echelon form of three image lines, bases of the null spaces of lines and of points in space, the right-hand side a singular system needs, and its whole solution set as one solution plus the null space."
composer: Fable 5.2
reviewer: Opus 5.5
---
Three lane markings should run together in one vanishing point. Three points measured in space should fix one plane. Four point matches should fix one homography. Behind each of these is a small system of linear equations, and before you write code to solve it, ask one question: **how many solutions are there?** None, exactly one, or a whole family?

Look at three equations in $x$ and $y$. Each one is a line, and a solution is a point on all three lines.

![Three equations in $x$ and $y$ are three lines. They can share one point, no point at all, or, when all three are the same line, every point of that line.](figure:three_cases)

So counting the equations does not answer the question. One of them may only repeat what the others say, and then more freedom is left than you expect. Or it may contradict them, and then nothing satisfies them all. The goal of this problem is to find out what each equation adds: something new, nothing, or a contradiction. Then you know whether there is a solution at all, and whether the one that your code returns is the only one.

You need the [elimination](concept:elimination) of *Three Matches, One Affine Map*. You also need pixels written as $(x, y, 1)$, in [homogeneous coordinates](concept:homogeneous-coordinates), and lines written as $(a, b, c)$, as in *Normals, Areas and Lines Through Points*.

You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers. They are whole numbers or fractions with small denominators. Keep the fractions as fractions.

Vectors are columns, and a matrix acts on the vector to its right. A pixel is $(x, y)$ with $x$ to the right and $y$ down, as in an image. No answer depends on which way $y$ points.
