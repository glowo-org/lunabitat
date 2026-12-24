---
title: When the Data Cannot Decide
subject: linalg
rating: 1400
tags: [linear-algebra, least-squares, motion]
similar: [best-fit-by-hand, what-a-fit-can-reach, lucas-kanade, harris-response, count-the-solutions]
skills: [regularized-least-squares, least-squares]
assumes: [least-squares]
gist: "Weighted and damped least squares by hand on two windows of an optical-flow tracker, one at a corner and one on an edge: the weighted flow, the normal flow, the damped flow and what it costs in squared leftovers, and the flow damped towards a prior."
composer: Fable 5.2
reviewer: Opus 5.5
---
A tracker follows a point from one video frame to the next. *Lucas–Kanade Flow* does it with a small window around the point. Every pixel of the window gives one equation for the motion, and least squares finds the motion that fits all of them best.

This works at a corner, where the pixels see the brightness change in different directions. On a straight edge it fails.

![An edge seen through a small window, in two frames. Each arrow is a motion that turns the first view into the second; the green one goes straight across.](figure:aperture)

The edge may have moved straight across. It may also have moved a long way along itself. Inside the window both look the same, so one direction of the motion stays open, and the equations cannot decide it.

But you believe something before you look at the data. The motion is probably small, or close to the motion of the last frame. And a pixel in the middle of the window is more likely to move with the point than a pixel at the rim.

The goal of this problem is to put such beliefs into the fit, so that every window gets an answer. Where the data cannot decide, your belief decides. Fits like these are called **weighted** and **damped** (or **regularised**) least squares. They sound like new methods. You will find that they are the least squares you know, on a system with an equation changed or a few equations added.

You need [least squares and its normal equations](concept:least-squares) from *The Line Nobody Is On*, the [projection onto a direction](concept:vector-projection) from *Along the Line and Away from It*, and a system with [a whole line of solutions](concept:rank-nullspace) from *None, One or a Line of Them*.

These conventions hold for the whole problem:

- The motion of a window between the two frames is its **flow** $f = (u, v)$, in pixels: $u$ to the right and $v$ **down**, as in an image. Pictures of flows are drawn the same way.
- Vectors are columns.

You work with pencil and paper and type your answers into a form, and every attempt gets other numbers. Every answer is a whole number or a fraction. Type a fraction as a fraction, such as `-7/12`; a sum such as `(3/7)^2 + (5/7)^2` works too.
