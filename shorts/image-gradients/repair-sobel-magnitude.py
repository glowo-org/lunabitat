"""Find an edit that changes only the other Sobel component."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

POSITIONS = {
    (0, 1): ("top middle", "giữa hàng trên"),
    (2, 1): ("bottom middle", "giữa hàng dưới"),
    (1, 0): ("middle left", "bên trái của hàng giữa"),
    (1, 2): ("middle right", "bên phải của hàng giữa"),
    (0, 0): ("top left", "góc trên bên trái"),
    (2, 2): ("bottom right", "góc dưới bên phải"),
    (1, 1): ("centre", "ô chính giữa"),
}


def make(rng):
    axis = int(rng.integers(2))
    edge = int(rng.choice([0, 2]))
    diagonal = int(rng.choice([0, 2]))
    change = (edge, 1) if axis == 0 else (1, edge)
    wrong_side = (1, edge) if axis == 0 else (edge, 1)
    choices = [change, wrong_side, (diagonal, diagonal), (1, 1)]
    en, vi = zip(*(POSITIONS[cell] for cell in choices))
    return {"axis": axis, "component": ["g_x", "g_y"][axis], "change": change,
            "cells": choices, "en": en, "vi": vi}


def check(p):
    import numpy as np

    gx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    good = []
    for y, x in p["cells"]:
        patch = np.full((3, 3), 5)
        patch[y, x] += 1
        pair = [(patch * kernel).sum() for kernel in (gx, gx.T)]
        if pair[p["axis"]] == 0 and np.hypot(*pair) > 0:
            good.append([y, x])
    assert good == [p["change"]]


ASK = {
    "en": "All pixels in a 3 × 3 patch have the same brightness. Increase just one pixel by 1. Which edit increases the Sobel gradient magnitude at the centre while leaving ${{ component }}$ unchanged?",
    "vi": "Các điểm ảnh trong một vùng 3 × 3 có cùng độ sáng. Tăng độ sáng của đúng một điểm ảnh thêm 1. Chọn điểm nào để độ lớn gradient Sobel ở tâm tăng, còn ${{ component }}$ giữ nguyên?",
}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [
    ({"en": "{{ en[1] }}", "vi": "{{ vi[1] }}"},
     {"en": "This pixel changes the very component you need to keep fixed.", "vi": "Điểm ảnh này làm đổi chính thành phần cần giữ nguyên."}),
    ({"en": "{{ en[2] }}", "vi": "{{ vi[2] }}"},
     {"en": "A corner contributes to both Sobel components.", "vi": "Điểm ảnh ở góc đóng góp vào cả hai thành phần Sobel."}),
    ({"en": "{{ en[3] }}", "vi": "{{ vi[3] }}"},
     {"en": "The centre has zero weight in both kernels, so the magnitude stays zero.", "vi": "Ô chính giữa có trọng số 0 trong cả hai kernel, nên độ lớn vẫn bằng 0."}),
]
WHY = {
    "en": "At {{ en[0] }}, the weight for ${{ component }}$ is 0, but the other kernel has a nonzero weight. Changing that pixel gives a nonzero gradient.",
    "vi": "Tại vị trí {{ vi[0] }}, trọng số ứng với ${{ component }}$ bằng 0, còn kernel kia có trọng số khác 0. Đổi điểm ảnh đó làm gradient khác 0.",
}


HINTS = [
    {"en": "The weights in the ${{ component }}$ kernel.", "vi": "Các trọng số trong kernel của ${{ component }}$."},
    {"en": "Compare the two weights at one pixel.", "vi": "So hai trọng số tại cùng một điểm ảnh."},
]
