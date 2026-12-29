---
title: A narrow valley
kind: answer
fields: [walk]
label_walk: "The loss is $L = {{ show.loss }}$, and the run starts at S $= {{ show.start }}$. Each step is $w - \eta\,\nabla L(w)$ with $\eta = {{ show.valley_rate }}$. Drag 1, 2 and 3 to where the run stands after the first, the second and the third step. A point passes if it is at most 0.25 from the right place. For 2 and 3, the place that follows from your own point before is right too. If you move a point, work out the ones after it again."
on_walk: place_walk
within_walk: 0.25
---
Here is another model with two weights. This time you know the formula of its loss:

$$
L = {{ show.loss }}
$$

![The map of this loss, with its lowest point at $(0, 0)$. The run starts at S.](figure:your_valley)

The level lines are long and narrow. Such a loss is called a **valley**.

A run starts at S $= {{ show.start }}$. The learning rate is $\eta = {{ show.valley_rate }}$, and every step is a step of gradient descent, as before:

$$
w_\text{new} = w - \eta\,\nabla L(w)
$$

After each step, the run stands at another point. There it works out the gradient again, and takes the next step.

## What to submit

Where the run stands after the first, the second and the third step. On the next page, drag the points 1, 2 and 3 to these places. The numbers below the map say where a point is, $w_1$ first.

A point passes if it is at most 0.25 from the right place, which is a quarter of a square of the grid. For 2 and 3, the place that follows from your own point before is right too. So if you move a point, work out the ones after it again.
