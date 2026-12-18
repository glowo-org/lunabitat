---
title: The Line Nobody Is On
subject: linalg
rating: 1100
tags: [linear-algebra, geometry, least-squares]
similar: [split-along-a-line, count-the-solutions, lucas-kanade, ransac-line]
skills: [least-squares]
gist: "Least squares by hand: the best gain between two exposures of a patch and what it leaves over, the normal equations of a line through four edge points, that line and its sum of squared leftovers, then a disparity plane through four or five samples and the disparity it gives a new pixel."
composer: Fable 5.2
reviewer: Opus 5.5
---
An edge detector has marked a few pixels along a lane marking. The marking is straight, so the pixels should lie on one line. They do not. Each one is a little off, and no line passes through all of them.

![Five edge points of a straight marking. Each gray line passes through two of the points and misses the other three. No line passes through all five.](figure:nobody_on_it)

Nearly every measurement in vision looks like this. You have more measurements than unknowns, and noise makes them disagree a little. As a system of equations it has no solution, and *None, One or a Line of Them* would stop there. But you still need a line. So the question changes. It is no longer "which line passes through the points?". It is "which line misses them by the least?"

This problem answers it the way most vision code does first, with **least squares**. Each measurement is one equation. What an equation misses by is its **leftover**. You choose the unknowns that make the sum of the squared leftovers as small as it can be. That sounds like a search, but it is not one: the best choice solves a small system of equations, and you can find it exactly.

It is the first problem of the block on least squares. You need the projection of *Along the Line and Away from It*, the product $D^\top D$ of *Points as Rows*, and the elimination of *Three Matches, One Affine Map*.

These conventions hold for the whole problem:

- A **leftover** is the measured value minus the value the fit gives, in that order. Books and libraries call it a **residual**.
- A point of an image is $(x, y)$, with $x$ to the right and $y$ **down**.
- Vectors are columns.

You do everything by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers. The data are whole numbers. The answers are whole numbers or fractions with small denominators. Keep the fractions as fractions, and type them as fractions too, such as `9/7`. Pencil and paper are enough.
