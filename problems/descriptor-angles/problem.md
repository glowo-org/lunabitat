---
title: Nearest by Distance, Nearest by Angle
subject: linalg
rating: 900
tags: [linear-algebra, matching, features]
similar: [ncc-matching]
skills: [dot-product]
gist: Lengths, distance, cosine similarity and angle of small integer descriptors, then the nearest of three candidates by distance and by cosine.
composer: Fable 5.2
reviewer: Opus 5.5
---
Matching in vision rarely compares pixels. First, each thing to match (a patch around a keypoint, a face, a whole photo) is turned into a **descriptor**: a list of numbers, 128 of them for SIFT, 512 for a typical face or CLIP embedding. Descriptors are built so that things which look alike get lists which are alike. Finding a match then means: of all the descriptors you have stored, which one is *nearest* to this one?

A descriptor is a vector, so you can draw it as an arrow. Look at a query $q$ and two stored descriptors $a$ and $b$ in the plane:

![The same three arrows twice. Left: the tip of $a$ is closer to the tip of $q$. Right: $b$ points almost where $q$ points, so its angle with $q$ is smaller.](figure:two_rulers)

Which one is nearer to $q$? That depends on the ruler. Two rulers are in use everywhere: the **distance** between the tips, and the **angle** between the arrows.

Both come from one operation, the **dot product**. For two vectors with $n$ entries, multiply the entries in pairs and add the products:

$$
a \cdot b = a_1 b_1 + \dots + a_n b_n
$$

From it you get:

- the **length** (norm) of a vector, $\lVert a \rVert = \sqrt{a \cdot a}$;
- the **Euclidean distance** between two vectors, $\lVert a - b \rVert$, the length of their difference;
- their **cosine similarity**,

$$
\cos\theta = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
$$

where $\theta$, between $0^\circ$ and $180^\circ$, is the angle between them.

The descriptors of this problem have 3 or 4 small whole-number entries, so pencil and paper are enough. With 3 entries, the pages draw them as arrows in space. Arrows with 4 entries cannot be drawn on a flat page, so the pages draw each descriptor as bars, one bar per entry, the way a histogram is drawn. The formulas do not change, at 4 entries or at 128.

There is no code to write: you type numbers into a short form, and every attempt gets descriptors of its own.
