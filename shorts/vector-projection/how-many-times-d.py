"""The number c in p = c d, for a direction d that does not have length 1."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    import math

    while True:
        if rng.random() < 0.6:
            d = [int(v) * int(rng.choice([-1, 1])) for v in rng.permutation([3, 4])]
            v = [int(x) for x in rng.integers(-5, 8, 2)]
        else:
            d = [int(x) for x in rng.choice([-1, 1], 4)]
            v = [int(x) for x in rng.integers(-3, 6, 4)]
        dd, vd = sum(x * x for x in d), sum(x * y for x, y in zip(v, d))
        length = math.isqrt(dd)
        c, once = vd / dd, vd / length
        if vd == 0 or abs(c * 20 - round(c * 20)) > 1e-9 or abs(c) > 2 or v == d or sum(x != 0 for x in v) < len(v) // 2 + 1:
            continue
        if len({c, once, float(vd)}) == 3 and c != 1:
            return {"v": v, "d": d, "dd": dd, "vd": vd, "length": length, "c": round(c, 2), "once": round(once, 2)}


def check(p):
    import numpy as np

    # the one multiple of d that leaves a rest at a right angle to d
    v, d = np.array(p["v"], float), np.array(p["d"], float)
    tried = np.arange(-200, 201) / 20
    assert [c for c in tried if abs((v - c * d) @ d) < 1e-9] == [p["c"]]


ASK = {
    "en": "The projection of $v = ({{ v | join(', ') }})$ onto $d = ({{ d | join(', ') }})$ is $c\\,d$, a multiple of $d$. What is the number $c$?",
    "vi": "Hình chiếu của $v = ({{ v | join(', ') }})$ lên $d = ({{ d | join(', ') }})$ là $c\\,d$, một bội của $d$. Số $c$ bằng bao nhiêu?",
}
ANSWER = "c"
SLIPS = [
    ("once", {"en": "You divided by the length of $d$, which is {{ length }}. Divide by its square, $d \\cdot d = {{ dd }}$.", "vi": "Bạn đã chia cho độ dài của $d$, tức là {{ length }}. Phải chia cho bình phương của nó, $d \\cdot d = {{ dd }}$."}),
    ("vd", {"en": "That is $v \\cdot d$. It still has to be divided by $d \\cdot d$, because $d$ does not have length 1.", "vi": "Đó là $v \\cdot d$. Còn phải chia cho $d \\cdot d$, vì $d$ không có độ dài 1."}),
]
WHY = {
    "en": "The rest $v - c\\,d$ is at a right angle to $d$, so $v \\cdot d = c\\,(d \\cdot d)$. Here ${{ vd }} = {{ dd }}\\,c$, and $c = {{ c | num }}$.",
    "vi": "Phần còn lại $v - c\\,d$ vuông góc với $d$, nên $v \\cdot d = c\\,(d \\cdot d)$. Ở đây ${{ vd }} = {{ dd }}\\,c$, và $c = {{ c | num }}$.",
}
HINTS = [
    {"en": "The rest $v - c\\,d$ is at a right angle to $d$. What does that say about dot products?",
     "vi": "Phần còn lại $v - c\\,d$ vuông góc với $d$. Điều đó cho biết gì về các tích vô hướng?"},
    {"en": "It gives $v \\cdot d = c\\,(d \\cdot d)$. Work out the two dot products and solve for $c$.",
     "vi": "Ta được $v \\cdot d = c\\,(d \\cdot d)$. Tính hai tích vô hướng rồi giải ra $c$."},
]
