---
title: Keep the Worlds That Fit
subject: probability
rating: 1400
tags: [probability, simulation]
similar: [when-both-cameras-miss, which-machine-pays, what-a-flag-is-worth]
skills: [conditional-probability, bayes-rule]
assumes: [conditional-probability, bayes-rule]
gist: "One function that answers how likely a thing is after some others were seen, in any story of up to 12 things that are true or false, each with a chance that depends on at most two earlier ones; exact, or estimated within 0.02."
composer: Opus 5.6
reviewer: Opus 5.6
samples: 4
tl_min: 15
---
A filter has put a flag on a picture: did an image generator make it? Camera A has missed a pedestrian: does camera B miss them too? In *What a Flag Is Worth* and *When Both Cameras Miss* you answer such questions by hand. But it is the same question every time: **how likely is this, now that you have seen that?** An agent that sees only a part of its world meets it all the time.

Here you write one function that answers every question of this kind. The samples are small enough to check by hand. You need [conditional probability](concept:conditional-probability) and [Bayes' rule](concept:bayes-rule).

## A story

Fog and two cameras make a small **story**: a list of things that are true or false, decided one after the other.

![Each dot is a thing that is true or false. An arrow goes from a cause to a thing that depends on it.](figure:story)

The chance that a thing is true depends only on its **causes**: at most two things that come earlier. Such a story is also called a **Bayesian network**.

## Task

```python
def solve(causes: np.ndarray, chance: np.ndarray, seen: np.ndarray, ask: int) -> float
```

- `causes`, shape `(n, 2)`, $1 \le n \le 12$: row `i` says which things are the causes of thing `i`. The things are numbered from 0, and $-1$ means "no cause". A single cause stands first.
- `chance`, shape `(n, 2, 2)`: `chance[i, a, b]` is the chance that thing `i` is true when its first cause is `a` and its second is `b` (1 for true, 0 for false). A cause that is not there counts as 0.
- `seen`, shape `(n,)`: 1 or 0 for a thing you saw to be true or false, $-1$ for the others. What you saw, all of it together, has a chance of at least $1/10$.
- Return the chance that thing `ask` is true, given what you saw. You have not seen this thing itself. An answer within $0.02$ of the exact value passes, so a good estimate is enough. Each test may take 15 seconds.

## Example

```python
# 0: fog    1: camera A misses    2: camera B misses
causes = np.array([[-1, -1], [0, -1], [0, -1]])
chance = np.array([[[0.2, 0], [0, 0]],       # fog
                   [[0.05, 0], [0.6, 0]],    # A misses: without fog 0.05, in fog 0.6
                   [[0.1, 0], [0.5, 0]]])    # B misses: without fog 0.1, in fog 0.5
solve(causes, chance, np.array([-1, 1, -1]), 2)   # 0.4
```

This is the story in the figure: you saw camera A miss. Now B misses with a chance of 0.4. Before you saw anything, it was 0.18.

<!-- hints -->
A **world** says of every thing whether it is true. Which worlds fit what you saw?

<!-- hint -->
How likely is one such world?
<!-- /hints -->

## Note

**Seeing is not setting.** Cover the lens of camera A, and it misses. That tells you nothing about the fog, so B still misses with a chance of 0.18. But here nobody covered the lens: you saw A miss.
