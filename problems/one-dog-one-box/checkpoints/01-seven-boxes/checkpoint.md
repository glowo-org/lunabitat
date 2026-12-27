---
title: Seven boxes for three dogs
kind: answer
fields: [alarms]
label_alarms: "Threshold 1/2. From the top, each box claims the free dog with the highest IoU, if it is at least 1/2. Mark the lines of all **false alarms**."
marks_alarms: boxes
---
This photo has three dogs, A, B and C. The detector has drawn seven boxes:

![Your photo. Dashed: the boxes drawn by hand around the dogs. Blue: the boxes of the detector, numbered from the highest score down.](figure:your_photo)

Here is the list of the detector, with the highest score first. The columns A, B and C hold the IoU of each box with the box drawn by hand around that dog:

$$
\begin{array}{c|c|ccc} \text{box} & \text{score} & \text{A} & \text{B} & \text{C} \\ \hline {{ lines }} \end{array}
$$

## When a box counts

The boxes claim the dogs one after the other, from box 1 down to box 7. When it is the turn of a box:

- It looks only at the **free** dogs, those that no earlier box has claimed, and picks the one with the highest IoU.
- If this IoU is at least the **threshold**, here 1/2, the box **claims** the dog. From then on, the dog belongs to this box.

A box that claims a dog is a **find**. A box that claims no dog is a **false alarm**.

## What to submit

The same list waits on the submit page. Mark the lines of all false alarms there, and leave the finds unmarked.

The marks are judged together: you pass if you mark every false alarm and no find. The IoUs are rounded to two decimals, but none is so close to 1/2 that the rounding matters.

<!-- hints -->
Cross out a dog's column once a box claims it?

<!-- hint -->
A box's highest IoU is crossed out. What is left on its line?
<!-- /hints -->
