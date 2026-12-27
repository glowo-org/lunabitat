---
title: Four hundred new boxes
kind: predictions
---
This is the project as you find it.

## The data

The robot has recorded boxes on six days. For 600 of them, somebody measured the distance on the spot and wrote it down. The file `inputs.npz` holds three arrays. The link is at the end of this page; save the file beside your program. The project's notes describe the arrays like this:

- `boxes`, shape `(600, 4)`: one box per row, with four columns:
  - column 0: the **height** of the box, in pixels;
  - column 1: its **width**, in pixels;
  - column 2: its **foot**, the row of the image where the box ends at the bottom, in pixels from the top;
  - column 3: the **day** on which it was recorded, 1 to 6.
- `distance`, shape `(600,)`: the **label** of each box, which is the measured distance from the camera to the person, in metres.
- `new_boxes`, shape `(400, 4)`: boxes without a label, from the same six days, with the same four columns.

![The first three columns of one box. The foot is measured from the top of the image.](figure:one_box)

## The model

A person of height $H$ at distance $d$ gets a box of height $h = fH/d$. Here $f$ is the **focal length** of the camera in pixels, a fixed number: the larger it is, the larger everything comes out in the image. The project takes the same $H$ for everybody. Then $fH$ is one number $c$, and

$$
d \approx \frac{c}{h}
$$

Least squares finds $c$ from the 600 labels. This is the whole program:

```python
import numpy as np

data = np.load("inputs.npz")
boxes, distance, new_boxes = data["boxes"], data["distance"], data["new_boxes"]

x = 1 / boxes[:, 0]
c = (x @ distance) / (x @ x)  # 2144
error = distance - c * x      # label minus model

np.save("predictions.npy", c / new_boxes[:, 0])
```

## The result so far

The judge knows the true distances of the new boxes. Measured against them, the distances from this program are 5.6 m off on average. With the width and the foot of the box as further inputs of the model, it is still 5.5 m.

## What to submit

An array of shape `(400,)`, saved with `np.save`: for each new box the distance in metres, in the order of the rows of `new_boxes`. You may change anything in the program, or write your own.

You pass when your distances are at most 0.6 m off on average:

$$
\frac{1}{400} \sum_{i=1}^{400} \bigl| \text{your distance}_i - \text{true distance}_i \bigr| \le 0.6
$$

<!-- hints -->
Plot the 600 errors. Do some of them stand apart?

<!-- hint -->
The boxes with errors above 0: which column sets them apart?

<!-- hint -->
Two boxes of the same height, one from each group: should their distances differ?
<!-- /hints -->
