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

![Five edge points of a straight marking. Each gray line passes through two of the points and misses the other three.](figure:nobody_on_it)

Nearly every measurement in vision looks like this: there are more measurements than unknowns, and noise makes them disagree a little. As a system of equations it has no solution. But you still need a line. So the question changes from "which line passes through the points?" to "which line misses them by the least?"

The goal of this problem is to find that best answer exactly, by hand, and to see why no other does better. It sounds like a search through endlessly many lines. It is not: the misses of the best line follow one simple rule, and the rule leads straight to it. The same rule works for whatever else you measure. This is **least squares**: the sum of the squared misses is made as small as it can be.

You need the [projection](concept:vector-projection) of *Along the Line and Away from It*, the [transpose](concept:matrix-transpose) and the product $D^\top D$ of *Points as Rows*, and the [elimination](concept:gaussian-elimination) of *Three Matches, One Affine Map*.

What a fit misses a measurement by is its **leftover**: the measured value minus the value the fit gives, in that order. Books and libraries call it a **residual**. Vectors are columns.

You type your answers into a form, and every attempt gets other numbers. The answers are whole numbers or fractions with small denominators. Type a fraction as a fraction, such as `9/7`.
