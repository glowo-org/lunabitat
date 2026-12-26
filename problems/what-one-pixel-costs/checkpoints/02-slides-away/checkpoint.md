---
title: The object slides away
kind: answer
fields: [strips, dI]
label_strips: "At $t = {{ t }}$, how many square pixels per frame the shared area loses: because the width of the shared part shrinks (upper field), and because its height shrinks (lower field)"
label_dI: "The slope of the shared area at $t = {{ t }}$, with its sign, in square pixels per frame"
---
Now the car keeps its size, and it drives past. The box and the object are both {{ w }} pixels wide and {{ h }} pixels high. At $t = 0$ the box fits. From then on, the object slides {{ u }} pixels to the {{ side }} and {{ v }} pixels {{ fall }} per frame.

![The box (blue) and the object (orange) at $t = {{ t }}$. The arrow shows how the object has moved. Green: the part that they share.](figure:your_slide)

The shared part is a rectangle, and both of its sides get shorter. So it loses area in two ways at the same time. Its width shrinks, and a strip is lost at one side. Its height shrinks, and a strip is lost at the top or at the bottom.

Look at the moment $t = {{ t }}$. "Per frame" means a slope here: what is lost in a very short time, divided by that time. What is lost over one whole frame is a little different.

## What to submit

- How many square pixels per frame the shared area loses at $t = {{ t }}$ because its width shrinks (upper field), and how many because its height shrinks (lower field). Both are positive numbers.
- The slope of the shared area at $t = {{ t }}$, with its sign.

<!-- hints -->
Draw the green part a very short time later.

<!-- hint -->
Each lost strip: how long, and how thin?
<!-- /hints -->
