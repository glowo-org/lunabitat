"""Distinguish the orientations of bars with equal moment ratios."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"

CODE = [
    "0.5 * np.arctan2(2 * c, a - b)",
    "0.5 * np.arctan(2 * c / (a - b))",
    "np.arctan2(2 * c, a - b)",
    "0.5 * np.arctan2(a - b, 2 * c)",
]


def make(rng):
    from math import cos, sin

    import numpy as np

    scale = int(rng.choice([2, 3, 4, 5, 6, 8]))
    sign = int(rng.choice([-1, 1]))
    bars = [(2, sign), (-sign, 2)]
    moments = [(scale * x * x, scale * y * y, scale * x * y) for x, y in bars]

    def matches(code):
        for (x, y), (a, b, c) in zip(bars, moments):
            theta = eval(code, {"np": np, "a": a, "b": b, "c": c})
            if abs(x * sin(theta) - y * cos(theta)) > 1e-9:
                return False
        return True

    key = next(i for i, code in enumerate(CODE) if matches(code))
    return {"moments": moments, "key": key, "code": CODE[key]}


def check(p):
    import numpy as np

    good = []
    for i, code in enumerate(CODE):
        fits = []
        for a, b, c in p["moments"]:
            _, axes = np.linalg.eigh([[a, c], [c, b]])
            theta = eval(code, {"np": np, "a": a, "b": b, "c": c})
            fits.append(np.isclose(abs(axes[:, -1] @ [np.cos(theta), np.sin(theta)]), 1))
        if all(fits):
            good.append(i)
    assert good == [p["key"]]


ASK = {
    "en": r"Two white bars have centered moments $(a,b,c) = (\mu_{20}, \mu_{02}, \mu_{11})$: $({{ moments[0] | join(', ') }})$ and $({{ moments[1] | join(', ') }})$. Which code gives both long-axis angles from $x$, positive downwards?",
    "vi": r"Hai thanh trắng có momen trung tâm $(a,b,c) = (\mu_{20}, \mu_{02}, \mu_{11})$: $({{ moments[0] | join(', ') }})$ và $({{ moments[1] | join(', ') }})$. Đoạn nào tính đúng cả hai góc trục dài so với $x$, lấy chiều xuống làm chiều dương?",
}
RIGHT = "`{{ code }}`"
WRONG = [
    ("`" + CODE[1] + "`", {"en": "Both bars have the same quotient because both signs reverse. Their axes differ by a right angle.",
                          "vi": "Hai thanh cho cùng thương vì cả tử lẫn mẫu đều đổi dấu. Hai trục dài lại vuông góc."}),
    ("`" + CODE[2] + "`", {"en": "The moment angle from arctan2 is twice the axis angle.",
                          "vi": "Góc mà arctan2 tính từ các momen bằng hai lần góc của trục dài."}),
    ("`" + CODE[3] + "`", {"en": "Swapping the two arguments gives the angle of the wrong direction.",
                          "vi": "Đảo hai đối số sẽ cho góc của hướng khác."}),
]
WHY = {
    "en": "The signs of $2c$ and $a-b$ reverse together. Arctan2 keeps both signs, so its angles differ by 180°, giving perpendicular axes after halving.",
    "vi": "Cả $2c$ và $a-b$ cùng đổi dấu. Arctan2 giữ được cả hai dấu, nên hai góc lệch 180°, chia đôi thì được hai trục vuông góc.",
}


HINTS = [
    {"en": "What does a ratio lose about the signs?", "vi": "Lấy tỉ số thì mất thông tin gì về dấu?"},
]
