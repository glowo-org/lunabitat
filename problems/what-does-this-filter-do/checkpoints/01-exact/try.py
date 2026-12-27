"""Try your solve() at home: put this file beside your solution.py and run `python try.py`.

The three filters are made up. The judge has others, 200 of them.
"""
import numpy as np
from solution import solve

FILTERS = [
    [[0, 0, 0], [0, 0, 1], [0, 0, 0]],
    [[0.05, 0.1, 0.2], [0, 0.3, 0.1], [0.15, 0, 0.1]],
    [[-0.1, 0, -0.3], [-0.2, 2.5, -0.1], [-0.4, -0.3, -0.1]],
]
CALLS = 1


def reply(picture, K):
    picture = np.asarray(picture, dtype=float)
    assert picture.ndim == 2 and max(picture.shape) <= 32, "a picture is a 2D array, at most 32 pixels each way"
    assert picture.min() >= 0 and picture.max() <= 255, "every pixel must be from 0 to 255"
    h, w = picture.shape
    around = np.pad(picture, 1)  # pixels outside count as 0
    sums = sum(K[i, j] * around[i : i + h, j : j + w] for i in range(3) for j in range(3))
    return sums


print("The laboratory version: 1 call for each filter")
for number, K in enumerate(np.array(FILTERS, dtype=float), 1):
    calls = 0

    def act(picture):
        global calls
        calls += 1
        assert calls <= CALLS, f"act may be called {CALLS} time for each filter"
        return reply(picture, K)

    answer = np.asarray(solve(act))
    found = answer.shape == (3, 3) and np.abs(answer - K).max() <= 0.02
    print(f"filter {number}: {'found' if found else 'not found'}")
    if not found:
        print("the weights:", K, "your answer:", answer, sep="\n")
