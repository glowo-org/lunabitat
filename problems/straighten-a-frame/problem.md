---
title: Six Numbers, One Rotation
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, camera]
similar: [split-along-a-line, where-the-camera-stands, cross-product-lines, build-a-transform, what-a-fit-can-reach]
skills: [gram-schmidt, orthogonal-matrix]
gist: "Gram-Schmidt by hand: a frame from two vectors in the plane and in space, the rotation of the 6D representation, the factor T of A = QT, and a third vector that makes a mirror image."
composer: Fable 5.2
reviewer: Opus 5.5
---
A network looks at a photo of a cup and has to say how the cup is turned. The answer is a rotation: a matrix with three columns, each of length 1, each at a right angle to the other two. *The Transpose Leads Back* tested such matrices with $Q^\top Q = I$.

A network cannot give you such a matrix directly. Its last layer puts out plain numbers, and nothing makes nine plain numbers pass that test. After training they come close. They are never exact, and a matrix that is only close to a rotation also stretches what it turns.

So the network is asked for less: six numbers, any six. Read them as two arrows of space, $a_1$ and $a_2$. A fixed recipe then makes a rotation out of them.

![Left: two arrows, as a network gives them. They have some lengths, and some angle between them. Right: the three columns of the rotation that the recipe makes of them. The pale arrows are $a_1$ and $a_2$ again.](figure:six_numbers)

Look at the right picture. The first column $q_1$ keeps the direction of $a_1$. The second arrow is bent, until it stands at a right angle to the first. Both are cut to length 1. The third column costs no numbers at all: it is a cross product. Any two arrows that do not lie on one line give a rotation in this way, and an exact one. Many pose networks give their rotations like this today.

The recipe is much older than networks. It is called the **Gram–Schmidt process**, and vision uses it in other places too. It reads the pose of a flat marker from its homography. And the numbers that it meets on the way are one half of a factorisation of a matrix, which the block on least squares will need.

In this problem you run the recipe by hand. You need the part of a vector along a direction and what is left of it (*Along the Line and Away from It*), the cross product (*Normals, Areas and Lines Through Points*), orthonormal columns and the test $Q^\top Q = I$ (*The Transpose Leads Back*), and a product read by its columns (*Where the Basis Lands*).

You type vectors and matrices into a form, and every attempt gets other numbers. A real network gives numbers such as 0.83 and −1.27. Yours are whole numbers, chosen so that every answer is a whole number or a small fraction. Keep the fractions as fractions, and type them as they are: `5/11`, not 0.4545.

Vectors are written as columns. $\lVert v \rVert$ is the length of $v$. Paper and a pencil are enough.
