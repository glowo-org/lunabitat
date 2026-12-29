---
title: Four runs
kind: answer
fields: [down]
label_down: "Turn the arrow at each point to the steepest way down from there. Down means to a smaller loss. An arrow passes if it is at most 15° off."
on_down: turn_arrows
within_down: 15
---
This is the map of your model's loss. Somebody trains the model four times. Each run starts with weights of its own, chosen at random: the points 1 to 4.

![The loss of your model, and the four points where the runs start.](figure:four_places)

From each point, some ways lead down and others lead up. How steep a way is depends on its direction. In one direction the loss falls fastest, and this is the **steepest way down**. Only the beginning of the way counts, close to the point, and not where it would lead in the end.

## What to submit

On the next page, an arrow waits at each of the four points. Turn it to the steepest way down from its point. All arrows have the same length, because here only the direction counts.

An arrow passes if it is at most 15° off. On a clock, this is half of the way from one hour to the next.

<!-- hints -->
Which way from the point keeps the loss the same?

<!-- hint -->
Which way does a small step take you furthest from the level line?
<!-- /hints -->
