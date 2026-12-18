"""The steps of a rotation about a point that is not the origin, then a zoom."""
KIND = "order"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 6


def make(rng):
    return {"deg": int(rng.choice([30, 45, 60, 90])), "k": int(rng.choice([2, 3, 4]))}


def check(p):
    from itertools import permutations

    import numpy as np

    t = np.deg2rad(p["deg"])
    R, c, q = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]), np.array([3.0, 1.0]), np.array([5.0, -2.0])
    steps = [lambda v: v - c, lambda v: R @ v, lambda v: v + c, lambda v: p["k"] * v]
    want = p["k"] * (R @ (q - c) + c)
    good = []
    for way in permutations(range(4)):
        v = q
        for s in way:
            v = steps[s](v)
        if np.allclose(v, want):
            good.append(way)
    assert good == [(0, 1, 2, 3)]


ASK = {
    "en": r"Turn a point by ${{ deg }}^\circ$ about the centre $c$, then make everything {{ k }} times larger, measured from the origin. Put the steps in order.",
    "vi": r"Quay một điểm ${{ deg }}^\circ$ quanh tâm $c$, rồi phóng to mọi thứ {{ k }} lần tính từ gốc toạ độ. Xếp các bước theo đúng thứ tự.",
}
STEPS = [
    {"en": "subtract $c$", "vi": "trừ $c$"},
    {"en": "multiply by the rotation matrix $R$", "vi": "nhân với ma trận quay $R$"},
    {"en": "add $c$", "vi": "cộng $c$"},
    {"en": "multiply by {{ k }}", "vi": "nhân với {{ k }}"},
]
WHY = {
    "en": "$R$ turns about the origin. So first bring $c$ there, turn, and put $c$ back. The zoom comes last, because it is measured from the origin.",
    "vi": "$R$ quay quanh gốc toạ độ. Nên trước hết đưa $c$ về đó, quay, rồi đưa $c$ về chỗ cũ. Phép phóng to làm sau cùng, vì nó tính từ gốc toạ độ.",
}
HINTS = [
    {"en": "The matrix $R$ always turns about the origin. What do you have to do first, so that the turn happens about $c$?", "vi": "Ma trận $R$ luôn quay quanh gốc toạ độ. Trước đó phải làm gì để phép quay diễn ra quanh $c$?"},
    {"en": "After $R$, the centre still sits at the origin. Finish the turn about $c$ completely before you think of the zoom.", "vi": "Sau khi nhân $R$, tâm quay vẫn đang nằm ở gốc toạ độ. Hãy làm xong hẳn phép quay quanh $c$ rồi mới nghĩ tới việc phóng to."},
]
