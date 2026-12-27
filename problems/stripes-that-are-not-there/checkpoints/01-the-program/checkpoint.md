---
title: Two lines at most
kind: code
max_changed_lines: 2
samples: 2
sample_expected: false
tl_min: 2
---
This program has made all the training pictures. It cuts a square out of the middle of a photo, turns it [gray](concept:luma), makes it four times smaller, and returns it with values from 0 to 1.

```python
import numpy as np


def solve(photo):
    # the largest square in the middle of the photo whose side can be divided by 4
    height, width, _ = photo.shape
    side = min(height, width) // 4 * 4
    top, left = (height - side) // 2, (width - side) // 2
    square = photo[top : top + side, left : left + side]
    # red, green and blue make one gray level
    gray = square @ np.array([0.299, 0.587, 0.114])
    # four times smaller, down and across
    small = gray[::4, ::4]
    # from 0 ... 255 to 0 ... 1
    return small / 255
```

Here is what it does to two pieces of cloth on a table, one with thin stripes and one without:

![Left: two pieces of cloth, in gray. Middle: the program makes broad stripes out of the thin ones. Right: how the two must come out.](figure:must_be)

These stripes are too thin for the small picture, so it must show one even gray instead.

## Task

Repair the program by changing at most **two lines**: replace a line, add one or delete one. Comments and blank lines do not count. A line that you write has at most 100 characters and holds one statement.

- `photo` is an RGB photo, a `uint8` array of shape `(H, W, 3)` with $256 \le H, W \le 700$.
- `solve` returns the small picture: an array of shape `(side // 4, side // 4)`, with values from 0 (black) to 1 (white).

## Judging

Nobody can say exactly how a real photo must look when it is small. So the judge has drawn six pictures of cloth on a table, for which it is known:

- **Striped cloth** must come out in one even gray. For stripes of 60 and 180 it is 120 if they are equally wide, and 150 if only a quarter of the cloth is dark.
- **Everything else** must keep its gray and its sharp sides.

The error of a small pixel, a pixel of the small picture, is how far it is from the gray that it must have, in gray levels from 0 to 255. Two numbers decide:

- **False stripes**: the mean error inside the striped cloths. At most **10** passes. The program as it is has about 80.
- **Damage**: the mean error everywhere else. At most **4** passes. The program as it is has 0.

Every picture must pass both. Your score is the false stripes of the worst picture: the lower, the better. The outermost small pixels of the picture and of every striped cloth do not count.

<!-- hints -->
Which pixels of the striped cloth get into `small`?

<!-- hint -->
The pixels that `small` leaves out: where can you still reach them?
<!-- /hints -->
