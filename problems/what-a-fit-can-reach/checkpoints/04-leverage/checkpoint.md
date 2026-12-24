---
title: Leverage
kind: answer
fields: [lev, move]
label_lev: "The leverage of each of your four points, the diagonal of $P$, for the x-positions $x = ({{ line.xs | join(', ') }})$: point 1 in the top box, point 4 in the bottom box"
label_move: "How far each of the four fitted rows moves when the row of point {{ k4.far_no }} moves by ${{ k4.slip }}$: point 1 in the top box, positive for down the image, negative for up"
---
An edge detector has marked four pixels of a straight lane marking, and you fit the line $y = m\,x + q$ to them, as in *The Line Nobody Is On*. Row $i$ of $A$ is $(x_i, 1)$, and $b$ holds the four measured $y_i$, the rows of the image where the edge was found.

![Your four edge points in the image, $y$ down, numbered from left to right. Point {{ k4.far_no }} lies far from the other three.](figure:far_given)

At the x-position of each point, the fitted line passes through some row of the image. These four **fitted rows** are $p = P\,b$, with the $P$ of checkpoint 2, $A\,(A^\top A)^{-1} A^\top$, for this $A$. Now $P$ has four rows and four columns, one for each point, and it is made of the $x_i$ alone.

How much does a point decide its own fitted row? Let the measured row of point $i$ move by one pixel: the fitted row at that point moves by $P_{ii}$, the number on the diagonal of $P$. It is called the **leverage** of point $i$.

## Task

Your points are {{ k4.points }}.

1. Find the leverage of each point.
2. Suppose the detector had found point {{ k4.far_no }} at row ${{ k4.yf_new }}$ instead of ${{ k4.yf }}$, that is {{ k4.slip_words }}. How far does each of the four fitted rows move?

## What to submit

- The four leverages, point 1 in the top box.
- The four moves, in the same order and with their signs: positive when the fitted row moves down the image, where $y$ grows, and negative when it moves up.

<!-- hints -->
Checkpoint 3: columns at a right angle, for the same plane?

<!-- hint -->
Gram–Schmidt: which column has the easier length to start with?

<!-- hint -->
For the moves: the change in $b$, as a vector?
<!-- /hints -->

## Note

A check before you send: the four leverages add up to exactly 2.
