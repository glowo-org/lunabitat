"""Decide whether an exact Gaussian blur fits a multiplication budget."""
KIND = "choice"
SECONDS = 20
SEED = "gaussian-kernel/cost-of-a-pixel"
COMPOSER = "GPT-6.2 Sol"

COUNT = 9


def make(rng):
    n = int(rng.choice([3, 5, 7, 9, 11, 13, 15]))
    budget = 2 * n + int(rng.choice([-1, 0, 2]))
    direct, split = n * n, n + n
    return {"n": n, "budget": budget, "direct": direct, "split": split, "fits": split <= budget}


def check(p):
    import numpy as np

    x = np.arange(p["n"]) - p["n"] // 2
    one = np.exp(-(x ** 2) / 20)
    grid = np.exp(-(x[:, None] ** 2 + x[None, :] ** 2) / 20)
    assert np.allclose(grid, one[:, None] * one[None, :])
    assert np.count_nonzero(grid) == p["direct"] > p["budget"]
    assert (np.count_nonzero(one) + np.count_nonzero(one) <= p["budget"]) == p["fits"]


ASK = {
    "en": "You need an exact, isotropic $ {{ n }} \\times {{ n }}$ Gaussian blur. You can afford {{ budget }} multiplications per pixel. Can you fit the budget? You may use 1D passes if they give the same blur. Count one multiplication per tap in each pass.",
    "vi": "Bạn cần làm mờ Gauss đẳng hướng $ {{ n }} \\times {{ n }}$ và có tối đa {{ budget }} phép nhân cho mỗi điểm ảnh. Có cách nào vừa giới hạn đó không? Có thể dùng các lượt 1D nếu cho cùng kết quả. Mỗi hệ số trong mỗi lượt cần một phép nhân.",
}
RIGHT = {
    "en": "{{ 'Yes' if fits else 'No' }}: the cheaper way takes {{ split }}.",
    "vi": "{{ 'Có' if fits else 'Không' }}: cách ít phép nhân hơn cần {{ split }} phép.",
}
WRONG = [
    ({"en": "No: it takes {{ direct }}.", "vi": "Không: cần {{ direct }} phép nhân."},
     {"en": "That counts the full 2D kernel. An isotropic Gaussian can use two 1D passes.",
      "vi": "Số đó tính cả kernel 2D. Gauss đẳng hướng có thể làm bằng hai lượt 1D."}),
    ({"en": "Yes: it takes {{ n }}.", "vi": "Có: cần {{ n }} phép nhân."},
     {"en": "That is the cost along one direction. The other direction needs a pass too.",
      "vi": "Số đó mới tính một hướng. Hướng kia cũng cần một lượt."}),
]
WHY = {
    "en": "The Gaussian splits into one {{ n }}-tap row pass and one {{ n }}-tap column pass, for {{ split }} multiplications. The full 2D pass takes {{ direct }}.",
    "vi": "Kernel Gauss tách thành một lượt theo hàng và một lượt theo cột, mỗi lượt có {{ n }} hệ số, tổng cộng {{ split }} phép nhân. Một lượt 2D cần {{ direct }} phép nhân.",
}

HINTS = [
    {"en": "Can the Gaussian split by axis?", "vi": "Kernel Gauss có tách được theo từng trục không?"},
]
