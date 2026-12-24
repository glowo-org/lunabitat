---
title: Normals, Areas and Lines Through Points
subject: linalg
rating: 1200
tags: [linear-algebra, geometry]
similar: [convex-hull, camera-projection]
skills: [cross-product, homogeneous-coordinates]
assumes: [homogeneous-coordinates]
gist: "Cross products by hand: the unit normal and area of a 3D triangle for a vertex order, the signed area and on-screen side of three pixels, then lines and their meeting points as homogeneous 3-vectors."
composer: Fable 5.2
reviewer: Opus 5.5
---
Which way does a surface face? How large is a triangle? Is a pixel to the left of an edge, or to the right? Where do two lines of an image cross? These look like four questions that need four formulas. One operation answers them all: the **cross product**.

![Three jobs of the cross product: the normal of a triangle in space, which side of an edge a pixel is on, and the point where two lines of an image meet.](figure:three_jobs)

It takes two vectors with three entries each and gives a third one, at a right angle to both. The goal of this problem is to see how that one vector can answer such different questions. Then, when vision asks one of them, you know what to compute and how to read the result.

You should already know the [dot product](concept:dot-product), the length of a vector, and that two vectors are perpendicular exactly when their dot product is 0. The cross product is defined on the way. You work by hand: you type numbers and vectors into a form, and every attempt gets other numbers. Every answer is a whole number, a fraction or a square root.
