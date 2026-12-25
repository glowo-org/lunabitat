---
title: Six Numbers, One Rotation
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, camera]
similar: [split-along-a-line, where-the-camera-stands, cross-product-lines, build-a-transform, what-a-fit-can-reach]
skills: [gram-schmidt, orthogonal-matrices]
assumes: [orthogonal-matrices]
gist: "Gram-Schmidt by hand: a frame from two vectors in the plane and in space, the rotation of the 6D representation, the factor T of A = QT, and a third vector that makes a mirror image."
composer: Fable 5.2
reviewer: Opus 5.5
---
A network looks at a photo of a cup and has to say how the cup is turned. The answer is a rotation: a matrix with three columns, each of length 1, each at a right angle to the other two.

A network cannot give you such a matrix directly. Its last layer puts out plain numbers. Nine of them come close to a rotation after training, but they are never exactly one, and a matrix that is only close also stretches what it turns.

So the network is asked for less: any six numbers. Read them as two arrows of space, $a_1$ and $a_2$. A fixed recipe then makes an exact rotation out of them, as long as the two arrows do not lie on one line. Many pose networks give their rotations like this today.

![Left: two arrows, as a network gives them. Right: the three columns of the rotation that the recipe makes of them. The pale arrows are $a_1$ and $a_2$ again.](figure:six_numbers)

The recipe is the **Gram–Schmidt process**, and it is much older than networks. In this problem you run it by hand. The goal is to turn arrows of any lengths, at any angles, into arrows of length 1 at right angles, and to know what the recipe keeps of the arrows you gave it and what it takes away.

You need the [part of a vector along a direction](concept:vector-projection) and what is left of it, the [cross product](concept:cross-product) (*Normals, Areas and Lines Through Points*), and [orthonormal columns](concept:orthogonal-matrices) with the test $Q^\top Q = I$ (*The Transpose Leads Back*).

You type vectors and matrices into a form, and every attempt gets other numbers. Every answer is a whole number or a small fraction. Type a fraction as it is: `5/11`, not 0.4545.

Vectors are columns, and $\lVert v \rVert$ is the length of $v$.
