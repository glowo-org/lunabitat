---
title: One step
kind: answer
fields: [land]
label_land: "Each run takes one step, $w - \eta\,\nabla L(w)$, with $\eta = {{ show.rate }}$. From one line to the next, the loss changes by {{ gap }}. Drag A′, B′ and C′ to where the steps from A, B and C end. A point passes if it is at most 0.5 off, half a square of the grid."
on_land: place_landings
within_land: 0.5
---
Three more runs of the same model have come to the points A, B and C. Now each of them takes one step.

![The same map, with the three runs. From one line to the next, the loss changes by {{ gap }}.](figure:three_starts)

A step of training goes against the gradient $\nabla L$ of the loss:

$$
w_\text{new} = w - \eta\,\nabla L(w)
$$

Here $w = (w_1, w_2)$ is the point where the run stands. The number $\eta$ (eta) is the **learning rate**. Somebody chooses it before the training starts, and it makes all steps longer or shorter. Training in such steps is called **gradient descent**.

So the step is an arrow, and it is $\eta$ times as long as the gradient. The length of the gradient says how steep the loss is at this point: how much it changes for each unit of distance, along the steepest way.

Nobody gives you the gradient. But you have the map.

## What to submit

Where each of the three runs stands after one step with $\eta = {{ show.rate }}$. On the next page, the points A′, B′ and C′ wait at A, B and C. Drag each one to its place.

A point passes if it is at most 0.5 away from the right place, which is half a square of the grid. Below the map, the form says how long each of your steps is. Everything else you can measure by eye.

<!-- hints -->
What do the lines around A tell you about steepness?

<!-- hint -->
Through A, from one line to the next: how far, and along which way?
<!-- /hints -->
