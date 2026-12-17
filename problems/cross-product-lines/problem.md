---
title: Normals, Areas and Lines Through Points
subject: linalg
rating: 1200
tags: [linear-algebra, geometry]
similar: [convex-hull, camera-projection]
skills: [cross-product, homogeneous-coordinates]
gist: "Cross products by hand: the unit normal and area of a 3D triangle for a vertex order, the signed area and on-screen side of three pixels, then lines and their meeting points as homogeneous 3-vectors."
composer: Fable 5.2
reviewer: Opus 5.5
---
Which way does a surface face? How large is a triangle? Is a pixel to the left of an edge, or to the right? Which line passes through two pixels, and where do two lines cross? These look like five questions that need five formulas. One operation answers all of them: the **cross product**. It takes two vectors with three entries each and gives you a third vector.

![Three jobs of the cross product: the normal of a triangle in space, which side of an edge a pixel is on, and the point where two lines of an image meet.](figure:three_jobs)

Compare it with the dot product, which you know. The dot product of two vectors is a number: it says how much they agree. The cross product is a vector that stands at a right angle to both of them. Its length is the area of the parallelogram the two span, and its direction flips when you swap the two. Vision uses each of these three facts every day.

You work by hand here. You type numbers and vectors into a short form, and every attempt gets other numbers.

The pages explain what you need, the cross product included. You should already know the dot product, the length of a vector, and that two vectors are perpendicular exactly when their dot product is 0. Pencil and paper are enough: every answer is a whole number, a fraction or a square root.
