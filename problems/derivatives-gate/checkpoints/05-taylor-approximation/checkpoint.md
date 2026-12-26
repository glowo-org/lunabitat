---
title: "Line and parabola: one step of training"
kind: answer
skills: [taylor-approximation]
fields: [line, par, reach]
label_line: "The loss after the step, by the line"
label_par: "The loss after the step, by the parabola"
label_reach: "The reach at $w = {{ w0 }}$, as a positive number"
---
This is the loss of checkpoint 4 again:

$$
L(w) = {{ five.L }}
$$

Your weight is at $w = {{ w0 }}$. The next training step turns it by ${{ step }}$, so it goes to ${{ five.w1 }}$.

![The loss near your weight (blue). The step starts at the orange point.](figure:your_step)

A training program does not have this curve. It knows only what it can work out at the place where the weight is. From that, one can forecast what the step will bring. Take two such forecasts. Both start at $w = {{ w0 }}$ and agree with the curve there:

- the **line** in the loss and the slope;
- the **parabola** in the loss, the slope, and the slope of the slope.

The further you go, the more the two differ. The **reach** is the longest step from $w = {{ w0 }}$, up or down, after which they are at most ${{ limit }}$ apart.

## What to submit

- The loss after the step to $w = {{ five.w1 }}$, by the line.
- The loss after the same step, by the parabola.
- The reach at $w = {{ w0 }}$, as a positive number.
