---
title: Frame by frame
kind: answer
fields: [parts]
label_parts: "At $t = {{ t }}$, how many points per frame the IoU loses: because the top $I$ shrinks, as if $U$ stood still (upper field), and because the bottom $U$ grows, as if $I$ stood still (lower field)"
---
Go back to the slide of checkpoint 2. The box and the object are both {{ w }} pixels wide and {{ h }} pixels high, and the object slides {{ u }} pixels to the {{ side }} and {{ v }} pixels {{ fall }} per frame.

![The slide at $t = {{ t }}$. Green: the shared area $I$. The purple outline goes around $U$, all that the two cover together.](figure:both_areas)

Tables of results often give the IoU in **points**, from 0 to 100. This page does the same:

$$
\text{IoU} = 100 \cdot \frac{I}{U}
$$

While the object slides, the IoU falls for two reasons. The top $I$ shrinks, and the bottom $U$ grows. No new rule is needed to say what each of them costs: $\frac{1}{U}$ is $U^{-1}$.

## What to submit

How many points per frame the IoU loses at $t = {{ t }}$ because $I$ shrinks, as if $U$ stood still (upper field), and how many because $U$ grows, as if $I$ stood still (lower field). Both are positive numbers.

<!-- hints -->
While the object slides, what is $I + U$?

<!-- hint -->
$U^{-1}$: one formula inside another one?
<!-- /hints -->
