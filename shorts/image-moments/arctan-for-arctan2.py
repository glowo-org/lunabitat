'Distinguish the orientations of bars with equal moment ratios.'
KIND = 'multi'
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    k, m = sorted(rng.choice(range(1, 9), 2, replace=False).tolist())
    major, minor = [4 * k, k], [4 * m, m]
    def moments(values):
        a, b = values
        c = 2 * (a // 4)
        sign = int(rng.choice([-1, 1]))
        return [[a, b, c * sign], [b, a, -c * sign]]

    groups = [moments(major), moments(minor)]
    return {"steep": [v[1] for v in groups], "shallow": [v[0] for v in groups]}


def check(p):
    import numpy as np

    def fails(a, b, c):
        cov = np.array([[a, c], [c, b]])
        axis = np.linalg.eigh(cov)[1][:, -1]
        theta = 0.5 * np.arctan(2 * c / (a - b))
        return not np.isclose(abs(axis @ [np.cos(theta), np.sin(theta)]), 1)

    assert all(fails(*values) for values in p["steep"])
    assert not any(fails(*values) for values in p["shallow"])


ASK = {
    'en': 'For a shape with a unique long axis, code replaces `arctan2` with `arctan` of the argument ratio. For which moment triples $(\\mu_{20},\\mu_{02},\\mu_{11})$ does the axis come out wrong? Tick all.',
    'vi': 'Để tìm trục dài duy nhất của hình, mã dùng `arctan` của thương hai đối số thay cho `arctan2`. Với những bộ momen $(\\mu_{20},\\mu_{02},\\mu_{11})$ nào trục tính ra bị sai? Chọn tất cả.',
}
RIGHT = ["$({{ steep[0] | join(', ') }})$", "$({{ steep[1] | join(', ') }})$"]
WRONG = [
    ("$({{ shallow[%d] | join(', ') }})$" % i,
     {"en": "The second argument is positive here, so the ratio keeps the right quadrant.",
      "vi": "Đối số thứ hai dương nên lấy thương vẫn cho đúng góc phần tư."})
    for i in range(2)
]
WHY = {
    'en': 'When $\\mu_{20} < \\mu_{02}$, the second argument of `arctan2` is negative. Taking only the ratio loses that quadrant, and the half-angle gives the perpendicular axis.',
    'vi': 'Khi $\\mu_{20} < \\mu_{02}$, đối số thứ hai của `arctan2` âm. Dùng thương làm mất thông tin góc phần tư. Sau khi chia đôi góc, ta được trục vuông góc với trục đúng.',
}

HINTS = [
    {'en': 'What sign information does a ratio lose?', 'vi': 'Lấy thương làm mất thông tin gì về dấu?'},
]
