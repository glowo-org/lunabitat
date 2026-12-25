---
title: Count the Lines of Text
subject: bits-and-bobs
rating: 1300
libraries: [opencv]
tags: [pipeline, documents, projection]
similar: [count-coins, rectangle-sums]
skills: [projection-profiles, classical-segmentation-pipelines]
gist: Count the text lines on noisy synthetic page scans.
composer: Opus 5.5
reviewer: Opus 5.5
samples: [0]
---
Before an OCR engine can turn a scanned page into characters, the layout step splits the page into lines. Do the first part: count the lines of text on each page. The key is to add up the ink in each row. That turns the page into a one-dimensional signal, its **horizontal projection profile**, in which every line of text is a bump: counting lines becomes counting bumps.

![Read across, row by row: the more ink a row has, the longer its bar. This page has five lines, the last a single word, and two specks.](figure:page_and_profile)

Pages are light with dark text. Each line is a row of "words" (dark blobs of the same height with gaps between them) of varying length; one word alone is a line too. Line height and spacing change from page to page, and the spacing also varies a little within a page. The scan adds noise, uneven brightness and stray dark specks, which are not text, and the page may be rotated by up to half a degree.

## Task

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Return a `(B,)` integer array: the number of text lines on each page (2 to 30).

## Judging

A test passes if the count is exact on at least 95% of its pages.

## Note

Any method that counts well is fine. With the profile, first decide which pixels are ink, then count the bumps, but think about what a single speck, a short line or a slight rotation does to them.
