"""Repair the way two Sobel responses are combined."""
KIND = "choice"
SECONDS = 23
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]

ROOT = "np.sqrt(gx*gx + gy*gy)"
SUM = "abs(gx) + abs(gy)"
MAX = "max(abs(gx), abs(gy))"
SIGNED = "abs(gx + gy)"


def make(rng):
    a, b = [(3, 4), (4, 3), (6, 8), (8, 6)][int(rng.integers(4))]
    sx, sy = rng.choice([-1, 1], size=2).tolist()
    gy, gx = 2 * sy * b, 2 * sx * a
    defect = str(rng.choice([SUM, MAX, SIGNED]))
    values = {ROOT: (gx ** 2 + gy ** 2) ** 0.5, SUM: abs(gx) + abs(gy),
              MAX: max(abs(gx), abs(gy)), SIGNED: abs(gx + gy)}
    expected = 10 if a < 6 and b < 6 else 20
    right, = [expr for expr, value in values.items() if expr != defect and value == expected]
    return {"code": f"gx = (W * Gx).sum()\ngy = (W * Gy).sum()\nm = {defect}",
            "gx": gx, "gy": gy, "right": right, "wrong": [rule for rule in values if rule not in (right, defect)],
            "x": a, "y": b, "sx": sx, "sy": sy, "want": expected}


def check(p):
    import math
    import numpy as np

    x, y = p["x"], p["y"]
    window = np.zeros((3, 3), int)
    window[1, 1 + p["sx"]] = x
    window[1 + p["sy"], 1] = y
    want = math.hypot(2 * x, 2 * y)

    def run(code):
        scope = {"np": np, "W": window, "Gx": np.array(GX), "Gy": np.array(GY)}
        exec(code, scope)
        assert (scope["gx"], scope["gy"]) == (p["gx"], p["gy"])
        return scope["m"]

    assert want == p["want"] and run(p["code"]) != want
    before = p["code"].rsplit("\n", 1)[0]
    for expr in [p["right"], *p["wrong"]]:
        assert (run(f"{before}\nm = {expr}") == want) == (expr == p["right"])


ASK = {
    "en": "`W` is a pixel window, `Gx` and `Gy` are the Sobel kernels. With responses {{ gx }} and {{ gy }}, the gradient’s length `m` is wrong. What should replace its formula?\n\n```python\n{{ code }}\n```",
    "vi": "`W` là cửa sổ điểm ảnh, `Gx` và `Gy` là hai kernel Sobel. Với hai đáp ứng {{ gx }} và {{ gy }}, độ dài `m` của gradient ra sai. Nên dùng công thức nào cho `m`?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ wrong[%d] }}`" % i,
     {"en": "{% if 'max' in wrong[" + str(i) + "] %}Taking the larger response discards the smaller one.{% elif ' + abs' in wrong[" + str(i) + "] %}That adds the two lengths as if they lay in one line, but they are at right angles.{% else %}Adding the signed responses can cancel part of the edge before you take the absolute value.{% endif %}",
      "vi": "{% if 'max' in wrong[" + str(i) + "] %}Chỉ lấy đáp ứng lớn hơn thì bỏ mất đáp ứng kia.{% elif ' + abs' in wrong[" + str(i) + "] %}Cộng hai giá trị tuyệt đối là cộng hai độ dài, trong khi chúng nằm theo hai hướng vuông góc.{% else %}Cộng hai đáp ứng có dấu có thể khiến chúng triệt tiêu một phần trước khi lấy trị tuyệt đối.{% endif %}"})
    for i in range(2)
]
WHY = {
    "en": r"Square the two responses before adding them, then take the square root: $\sqrt{ {{ '(%d)' % gx if gx < 0 else gx }}^2 + {{ '(%d)' % gy if gy < 0 else gy }}^2 } = {{ want | num }}$.",
    "vi": r"Bình phương riêng từng đáp ứng rồi cộng lại và lấy căn: $\sqrt{ {{ '(%d)' % gx if gx < 0 else gx }}^2 + {{ '(%d)' % gy if gy < 0 else gy }}^2 } = {{ want | num }}$.",
}
HINTS = [
    {"en": "`gx` and `gy`: two parts of one arrow.", "vi": "`gx` và `gy`: hai thành phần của cùng một mũi tên."},
]
