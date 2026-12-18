---
title: Leverage
kind: answer
fields: [lev, move]
label_lev: "The leverage of each of your four points, the diagonal of $P$, for the x-positions $x = ({{ line.xs | join(', ') }})$: point 1 in the top box, point 4 in the bottom box"
label_move: "How far each of the four fitted rows moves when the row of point {{ k4.far_no }} moves by ${{ k4.slip }}$: point 1 in the top box, positive for down the image, negative for up"
---
## Back to the edge points

In *The Line Nobody Is On* an edge detector marked a few pixels of a straight lane marking, and you fitted the line $y = m\,x + q$ to them. Each point gave one row $(x_i, 1)$ of $A$, and $b$ held the rows $y_i$ of the image where the edge was found.

Here are four such points. Number them from left to right.

![Your four edge points, numbered from left to right. Point {{ k4.far_no }} lies far from the other three.](figure:far_given)

At the x-position of each point, the fitted line passes through some row. These four **fitted rows** are $p = P\,b$, with the same $P = A\,(A^\top A)^{-1} A^\top$ as before. $P$ now has four rows and four columns, one for each point.

Look at what $P$ is made of: the x-positions $x_i$ of your points, and nothing else. The rows $y_i$, the measurements, are not in it.

Now read $p = P\,b$ one entry at a time:

$$
p_i = P_{i1}\,b_1 + P_{i2}\,b_2 + P_{i3}\,b_3 + P_{i4}\,b_4
$$

So $P_{ij}$ says how far the fitted row at point $i$ moves when the measured row of point $j$ moves by one pixel. The number on the diagonal, $P_{ii}$, says how far the line follows point $i$ itself. It is called the **leverage** of point $i$.

<!-- page -->

## The matrix, without an inverse

$A\,(A^\top A)^{-1} A^\top$ is long work for four points. The last checkpoint showed a better way: describe the same plane with orthogonal columns.

The columns of $A$ are $x$ and the column of ones, $\mathbf{1}$. They are not orthogonal. Take from $x$ its part along $\mathbf{1}$. By the example of checkpoint 1 that part is the mean $\bar{x}$ in every entry. What is left is the **centred** column:

$$
c_i = x_i - \bar{x}
$$

Its entries add up to zero, so $c$ is orthogonal to $\mathbf{1}$. And $\mathbf{1}$ and $c$ span the same plane as $\mathbf{1}$ and $x$. This is one move of Gram–Schmidt, and it is the centring of *The Line Nobody Is On*.

For orthogonal columns you may project onto one column at a time and add. Neither column has the length 1, so each projection keeps its own division:

$$
P = \frac{\mathbf{1}\,\mathbf{1}^\top}{n} + \frac{c\,c^\top}{c^\top c} \qquad P_{ij} = \frac{1}{n} + \frac{c_i\,c_j}{S}
$$

Here $n$ is the number of points and $S = c^\top c$ is the sum of the squares $c_i^2$.

## An example with three points

Take three points at the x-positions $x = (1, 2, 6)$. Their mean is $\bar{x} = 3$, so $c = (-2, -1, 3)$, and $S = 4 + 1 + 9 = 14$ is the sum of its squares.

$$
P = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix} + \frac{1}{14}\begin{bmatrix} 4 & 2 & -6 \\ 2 & 1 & -3 \\ -6 & -3 & 9 \end{bmatrix} = \frac{1}{42}\begin{bmatrix} 26 & 20 & -4 \\ 20 & 17 & 5 \\ -4 & 5 & 41 \end{bmatrix}
$$

The leverages are the diagonal: $\tfrac{26}{42}$, $\tfrac{17}{42}$ and $\tfrac{41}{42}$. The third point lies far from the other two, and its leverage is nearly 1.

Now let the row of the third point move 2 pixels down. The fitted rows move by 2 times the column of $P$ that belongs to the third point:

$$
2 \cdot \frac{1}{42}\begin{bmatrix} -4 \\ 5 \\ 41 \end{bmatrix} = \begin{bmatrix} -\tfrac{4}{21} \\[0.35em] \tfrac{5}{21} \\[0.35em] \tfrac{41}{21} \end{bmatrix}
$$

![The example. The third point moves 2 pixels down, from the ring to the dot. The fitted line turns from the gray one to the green one. The numbers say how far it moves at each of the three x-positions.](figure:lever_example)

At the third point the line follows almost all the way: $\tfrac{41}{21}$ of the 2 pixels. At the first point it moves **up**, by $\tfrac{4}{21}$. The line turns like a seesaw.

## Task

Your four edge points are {{ k4.points }}. Point {{ k4.far_no }}, at $({{ k4.xf }}, {{ k4.yf }})$, is the far one.

1. Find the leverage of each of the four points: the diagonal of $P$.
2. Suppose the detector had found point {{ k4.far_no }} at row ${{ k4.yf_new }}$ instead of ${{ k4.yf }}$, that is {{ k4.slip_words }}. How far does each of the four fitted rows move?

## What to submit

- The four leverages, point 1 in the top box. Each is a fraction such as `17/42`. You may also type the sum you computed, such as `1/3 + 1/14`.
- The four moves, in the same order and with their signs: positive when the fitted row moves down the image, where $y$ grows, and negative when it moves up.

The checkpoint passes when both are right. A check before you send: the four leverages add up to exactly 2.
