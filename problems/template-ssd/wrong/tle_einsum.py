import numpy as np


def solve(image, template):
    win = np.lib.stride_tricks.sliding_window_view(image, template.shape)  # no Python loop, but every product is made
    return (np.einsum("yxij,yxij->yx", win, win) - 2 * np.einsum("yxij,ij->yx", win, template)
            + (template * template).sum())
