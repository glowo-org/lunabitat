---
title: From numbers to boxes
kind: code
tl_factor: 30
samples: [0]
sample_expected: false
---
One thing changes, and it stays changed to the end: a picture no longer holds one glyph. It holds **from none to six**. The glyphs are drawn as before, their boxes never overlap, and two boxes are always at least a pixel apart.

## One box is not enough

The network of checkpoint 1 ends in one class and four coordinates. It has no way to say "three glyphs", and no way to say "none".

You could give it six boxes, each with a flag for "this one is used". But which of the six outputs should describe which glyph? Sort the glyphs from left to right, say. Then two glyphs that stand almost above each other trade outputs when one of them moves by a pixel, and the loss punishes a right answer given in another order.

Detectors do not ask the picture for a list. They ask every place in the picture the same small question.

## What the answer looks like now

The answer for a set of pictures is a list of **detections**, as many as you see fit, in one array of shape `(K, 7)` with a row

```
[picture, class, score, x1, y1, x2, y2]
```

for each: the index of the picture it is in, the class, a **score** that says how sure you are of it, and the box. A picture may have several rows or none.

Such a list is measured by its [average precision (AP)](concept:average-precision), with the rules of *Average Precision*. For one class and one IoU threshold $t$:

1. **Rank.** Sort the detections of the class, from all pictures together, by score, highest first. Equal scores keep the order of their rows.
2. **Match.** Go down the ranking. A detection looks at the glyphs of its class in its own picture that no earlier detection has taken, and picks the one with the highest IoU (ties: the glyph listed first). If that IoU is at least $t$, the detection is a **true positive** and takes the glyph. Otherwise it is a **false positive**. A second detection of a glyph that is already taken is a false positive.
3. **Area.** The AP is the area under the curve of [precision against recall](concept:precision-and-recall), where the precision at recall $r$ is the best one reached at recall $r$ or more, and 0 when no recall that high is reached. A class without detections has an AP of 0.

The **mAP** at threshold $t$ is the mean of the AP over the five classes. From here on, the **score of a test** is the mean of its mAP at $t = 0.5$ and its mAP at $t = 0.75$: every glyph found once, with a tight box, and nothing else reported with confidence.

<!-- page -->

## One answer per cell

Lay a grid of 12×12 **cells** over the picture, each 8×8 pixels. The cell in row $i$ and column $j$ covers $x$ from $8j$ to $8j + 8$ and $y$ from $8i$ to $8i + 8$. Every cell answers: *is the centre of a glyph inside me? If so, which glyph is it, and what is its box?*

![Left: three glyphs, and the three cells that hold their centres. Right: the cell of the Example below. It gives the centre as fractions of its own side.](figure:cells)

Pool a 96×96 picture three times and the feature map is 12×12: it has a cell for every cell of the grid already. A 1×1 convolution turns the features of each cell into its answer, with the same weights in every cell. A network that goes from the picture to the answers of all cells in one pass is called a **one-stage detector**.

The answer of a cell is ten numbers: $t_o, t_x, t_y, t_w, t_h$ and five class scores $c_0, \dots, c_4$. They are **raw**: no activation has been applied. With $\sigma(t) = 1 / (1 + e^{-t})$, the cell in row $i$ and column $j$ means by them:

$$o = \sigma(t_o)$$

the **objectness**: how sure the cell is that the centre of a glyph lies in it;

$$x_c = 8\,(j + \sigma(t_x)) \qquad y_c = 8\,(i + \sigma(t_y))$$

the centre of the box, in pixels: $\sigma(t_x)$ says how far across the cell it lies, as a fraction, and $\sigma(t_y)$ how far down;

$$w = 24\, e^{t_w} \qquad h = 24\, e^{t_h}$$

the width and height of the box, as a factor on an **anchor** of 24 pixels, a common size for a glyph;

$$p_k = \frac{e^{c_k}}{\sum_m e^{c_m}}$$

the probability of each class, given that there is a glyph.

The cell's detection has the box $[x_c - w/2,\; y_c - h/2,\; x_c + w/2,\; y_c + h/2]$, the class $k$ with the largest $p_k$, and the score $o \cdot p_k$.

## The detector you are given

In this checkpoint the network is done and you get its raw output. Your part is to turn it into detections.

The numbers were written by a simulator, with the habits of a detector that trains several cells around each object to answer, as many detectors do:

- the cell that holds the centre of a glyph reports it, with a box that is a little off. Its neighbours often report the same glyph too, with their centres inside themselves and a lower objectness on average;
- now and then a glyph is taken for another class, and a cell fires on clutter;
- where the objectness says that nothing is there, the box and the class are noise.

## Task

```python
def solve(raw: np.ndarray) -> np.ndarray
```

- `raw` has shape `(M, 10, 12, 12)`, dtype `float32`, with `200 ≤ M ≤ 1500`: `raw[m, :, i, j]` holds `[t_o, t_x, t_y, t_w, t_h, c_0, c_1, c_2, c_3, c_4]` of the cell in row `i` and column `j` of picture `m`.
- Return the detections for all `M` pictures as one real array of shape `(K, 7)`, a row `[picture, class, score, x1, y1, x2, y2]` each, in any order.
- A picture may have at most **100** detections. An answer with more in any picture is not scored at all (WA); nothing is cut off for you. The scores may be any real numbers: only their order counts.

Only numpy is available.

## Judging

A test passes when its score, the mean of its mAP at IoU 0.5 and at IoU 0.75, is at least **0.85**. There are 4 tests.

The result page shows each test's score in thousandths, as if it were a count: 0.929 appears as 929/1000 "right".

The sample's `.npz` also holds its true boxes (`_boxes`, `_classes` and `_image`, the picture each box is in) and, for looking at, its pictures (`_images`). With your `solve` from *Average Precision* you can score yourself before you submit.

## Example

One cell: row `i = 2`, column `j = 5`, with the raw numbers

```python
[2.0, 0.0, -1.0986, 0.0, -0.6931,   0.0, 3.0, 0.0, 0.0, 0.0]
```

- $o = \sigma(2) = 0.8808$;
- $x_c = 8\,(5 + \sigma(0)) = 8 \cdot 5.5 = 44$ and $y_c = 8\,(2 + \sigma(-1.0986)) = 8 \cdot 2.25 = 18$;
- $w = 24\, e^{0} = 24$ and $h = 24\, e^{-0.6931} = 12$;
- $p_1 = e^3 / (e^3 + 4) = 0.8339$.

The detection is a cross (class 1) with the box `[32, 12, 56, 24]` and the score $0.8808 \cdot 0.8339 = 0.7345$.

## Note

- 144 cells answer for every picture and a picture has six glyphs at most. Most answers must go, and the objectness is there to say which.
- A glyph that three cells report is found once and is a false positive twice, each time with a high score. The cure is [NMS](concept:non-maximum-suppression). Boxes of different classes should not suppress each other, and boxes of different pictures never do.
- Drop the cells with a hopeless score before NMS, not after: that is also what keeps a picture under 100 detections. Do not be strict about what is hopeless, though: a detection with a low score can only come late in the ranking.
- The result page draws the pictures where you made the most mistakes.
