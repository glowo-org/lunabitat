---
title: Count the Lines of Text
tier: 2
rating: 1300
libraries: [opencv]
tags: [pipeline, documents, projection]
similar: [count-coins, rectangle-sums]
skills: [projection-profile, noise-rejection]
gist: Count the text lines on noisy synthetic page scans.
composer: Opus 5.5
reviewer: Opus 5.5
samples: [0]
---
Before a program can read a scanned page, it has to find the lines of text. You will do the first step: count them.

![A page, and beside every row of pixels a bar at the same height.](figure:page_and_profile)

Imagine squeezing the page sideways: in each row, the dark pixels slide together until no white is left between them. What you get is the bars: the **horizontal projection profile** of the page, one number per row, its amount of ink. Each line of text becomes a bump, so instead of looking for lines in an image, you count bumps in a list of $H$ numbers.

That page was clean. Most are not.

![Nine bumps, but only three lines (blue). The red bumps are specks of dirt; bump 6 is two of them.](figure:specks_and_short_line)

**Specks and short lines.** A line of one short word has short bars too, so it is easy to throw it away with the specks. Compare bump 5 with the red ones. What tells them apart?

![Three lines of a wide page, drawn twice as tall as they are. Compare the gaps between the bumps.](figure:half_a_degree)

**A page that is not straight.** On a turned page, one end of a line is higher than the other, so its bump spreads over more rows. On some pages only a few empty rows are left between two lines. If your rule smooths the profile or fills small holes in it, check that it does not join two lines.

**Noise and uneven light.** The grey levels are noisy, and the paper is darker on one side. You choose what counts as dark.

## Task

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` has shape `(B, H, W)`: $B$ grey pages, dark text on light paper, values in $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Return a `(B,)` integer array: the number of text lines on each page (2 to 30).

The pages are synthetic: a line is made of "words" side by side, dark blocks of the same height. Lines have different lengths. Their height and spacing change from page to page, and a little within a page. A page is turned by at most half a degree, either way.

## Judging

A test passes if the count is exact on at least 95% of its pages. With fewer than 20 pages, that means every page.

## Note

Before you write a rule, plot the profile of a few pages. Then test the rule on four cases: a single speck, several specks at nearly the same height, a short last line, and two lines with a narrow gap.
