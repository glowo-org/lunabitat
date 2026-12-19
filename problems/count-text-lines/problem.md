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
Before an OCR engine (a program that turns a picture of text into characters) can read a page, something has to find the lines of text on it. You do the first part: look at a scanned page and say how many lines it has.

![A small page, drawn without noise. It has five lines of text. The last one is a single word, and it still counts. The two specks (circled in red) are dirt, not text.](figure:what_counts)

**The page.** Paper is light and text is dark. A line is a row of "words": dark blobs of the same height, with gaps between them. Some lines are long and some are short. Line height and spacing change from page to page. Within a page the lines have the same height, but the spacing still varies a little.

**The scan.** A scanner adds its own problems. Every pixel carries some noise, the brightness is uneven across the page, and there may be stray dark specks. The page may also be rotated by up to half a degree, so a line can start a few rows higher or lower than it ends.

## Task

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Return a `(B,)` integer array: the number of text lines on each page (2 to 30).

## Judging

A test passes if the count is exact on at least 95% of its pages.

## Note

Any method that counts well is fine. A classic one is the **horizontal projection profile**: for each row of the page, measure how much ink the row has. You get one number per row. Each line of text makes a bump, and the paper between two lines makes a gap. Now you count bumps instead of lines. Before that, you have to decide which pixels are ink. Remember the noise and the uneven brightness.

![The same page without its specks. Read across, row by row: the more ink a row has, the longer its bar. Five lines, five bumps.](figure:page_and_profile)

On a real scan the bumps are less tidy. Look at what a speck does: its rows have ink too, so it makes a tiny bump of its own. A short line makes a small bump as well, but that one must count. How can you tell the bump of a speck from the bump of a short line?

![The lower part of the page, with its specks. The two red bumps must not count; the orange one must.](figure:speck_and_short_line)

A small turn matters too. When the page is turned, the two ends of a line lie in different rows, so its bump spreads over more rows and gets sloping sides, and the gap to the next line gets narrower.

![Two lines across a wide page (top) and their profile with the rows drawn larger (bottom). Half a degree is hard to see on the page, but it leaves fewer empty rows between the bumps.](figure:half_degree)
