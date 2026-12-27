---
title: A stricter threshold
kind: answer
fields: [alarms]
label_alarms: "Threshold 3/4. From the top, each box claims the free dog with the highest IoU, if it is at least 3/4. Mark the lines of all **false alarms**."
marks_alarms: boxes
---
Sometimes a box that fits roughly is of no use. Think of a program that cuts every dog out of its photo: with a rough box, it cuts off the head or the tail. For such a program, you want to know how many dogs the detector finds with a box that fits closely.

So the threshold goes up, from 1/2 to 3/4. The photo, the seven boxes and all the IoUs are the same as before:

![Your photo. Dashed: the boxes drawn by hand around the dogs. Blue: the boxes of the detector, numbered from the highest score down.](figure:your_photo)

$$
\begin{array}{c|c|ccc} \text{box} & \text{score} & \text{A} & \text{B} & \text{C} \\ \hline {{ lines }} \end{array}
$$

The rule is the same, with 3/4 in place of 1/2: a box claims the free dog with the highest IoU, if this IoU is at least 3/4. A dog is free if no earlier box has claimed it. A box that claims a dog is a find, and a box that claims no dog is a false alarm.

## What to submit

Mark the lines of all false alarms at the threshold 3/4.

Again the marks are judged together: you pass if you mark every false alarm and no find. No IoU is so close to 3/4 that the rounding matters.

<!-- hints -->
Which dogs are free again at 3/4?
<!-- /hints -->
