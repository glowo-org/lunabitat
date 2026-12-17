---
title: Along the Line and Away from It
subject: linalg
rating: 1000
tags: [linear-algebra, geometry]
similar: [ransac-line]
skills: [vector-projection, dot-product]
gist: Projection of a vector onto a non-unit direction, its orthogonal remainder, a point-to-line distance and a mirror image, by hand in 2D or 3D.
composer: Fable 5.2
reviewer: Opus 5.5
---
Fit a line to the edge points of an image, and you judge each point by how far it is from the line. Shade a matte surface, and its brightness depends on how much of the light comes in along the surface's normal. Look for a highlight on a shiny surface: it sits where the light, mirrored about the normal, goes into the eye.

![Three places where vision splits a vector. Left: each point's distance from a line (green). Middle: the part of the light $l$ that falls along the normal $n$ (purple). Right: $l$ mirrored about $n$.](figure:three_uses)

These look like three different problems, but they use one move. You take a vector apart into two pieces: the piece **along** a direction, and the piece **away from** it, at a right angle. In this problem you make that move by hand.

An attempt gives you a vector and a direction, and a point and a line, in 2D or in 3D, all with small whole-number coordinates. You type numbers and vectors into a short form. Another attempt gives other numbers, and sometimes asks a question the other way round.

Vectors are written as columns, and points by their coordinates, such as $(x, y)$. Paper and a pencil are enough: every answer is a fraction or a square root.
