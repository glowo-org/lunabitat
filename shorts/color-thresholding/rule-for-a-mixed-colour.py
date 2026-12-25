"""The rule for a colour with two high channels."""
KIND = "choice"
SECONDS = 30
SEED = "color-segmentation/rule-for-a-mixed-colour"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

#: name, the two high channels, the low one
TARGETS = [("yellow", "vàng", "R", "G", "B"), ("magenta", "hồng tím (magenta)", "R", "B", "G"), ("cyan", "xanh lơ (cyan)", "G", "B", "R")]
NAMES = {"R": ("red", "đỏ"), "G": ("green", "xanh lá"), "B": ("blue", "xanh dương")}


def make(rng):
    en, vi, a, b, c = TARGETS[int(rng.integers(3))]
    if rng.integers(2):
        a, b = b, a
    high, low = float(rng.choice([0.8, 0.9])), float(rng.choice([0.1, 0.2]))
    pixel = {a: high, b: 1.0, c: low}
    return {"en": en, "vi": vi, "a": a, "b": b, "c": c, "a_en": NAMES[a][0], "a_vi": NAMES[a][1], "b_en": NAMES[b][0], "b_vi": NAMES[b][1],
            "pixel": [pixel[k] for k in "RGB"], "least": high, "low": low}


def check(p):
    import numpy as np

    a, b, c = ("RGB".index(p[k]) for k in "abc")
    pure = np.eye(3) * 0.9 + 0.1
    pixels = np.array([p["pixel"], [1, 1, 1], pure[a], pure[b], [0.4, 0.4, 0.4]])
    A, B, C = pixels[:, a], pixels[:, b], pixels[:, c]
    rules = [(A - C > 0.5) & (B - C > 0.5), (A - C > 0.5) | (B - C > 0.5), (A > 0.7) & (B > 0.7), A - np.maximum(B, C) > 0.5]
    assert [r.tolist() == [True, False, False, False, False] for r in rules] == [True, False, False, False]
    # as the slips say
    assert rules[1].tolist() == [True, False, True, True, False] and rules[2][1] and rules[3].tolist() == [False, False, True, False, False]


ASK = {
    "en": "You look for {{ en }} pixels, such as $(R, G, B) = ({{ pixel | map('num') | join(', ') }})$. White, gray, pure {{ a_en }} and pure {{ b_en }} pixels must stay out. Which rule does it?",
    "vi": "Bạn tìm các điểm ảnh màu {{ vi }}, như $(R, G, B) = ({{ pixel | map('num') | join(', ') }})$. Các điểm trắng, xám, {{ a_vi }} thuần và {{ b_vi }} thuần phải bị loại. Quy tắc nào làm được?",
}
RIGHT = r"$\min({{ a }}, {{ b }}) - {{ c }} > 0.5$"
WRONG = [
    (r"$\max({{ a }}, {{ b }}) - {{ c }} > 0.5$", {"en": "One high channel is enough for this rule, so pure {{ a_en }} and pure {{ b_en }} get in.", "vi": "Quy tắc này chỉ cần một kênh cao, nên {{ a_vi }} thuần và {{ b_vi }} thuần lọt vào."}),
    ({"en": "${{ a }} > 0.7$ and ${{ b }} > 0.7$", "vi": "${{ a }} > 0.7$ và ${{ b }} > 0.7$"}, {"en": "White passes this too. The rule must also ask for a low ${{ c }}$.", "vi": "Màu trắng cũng qua được. Quy tắc còn phải đòi ${{ c }}$ thấp."}),
    (r"${{ a }} - \max({{ b }}, {{ c }}) > 0.5$", {"en": "That is the rule for {{ a_en }}. In {{ en }}, ${{ b }}$ is high as well, so the difference is small.", "vi": "Đó là quy tắc cho màu {{ a_vi }}. Ở màu {{ vi }}, ${{ b }}$ cũng cao, nên hiệu này nhỏ."}),
]
WHY = {
    "en": r"Both ${{ a }}$ and ${{ b }}$ must be far above ${{ c }}$, so test the smaller of them: ${{ least | num }} - {{ low | num }}$ here. White and gray give 0.",
    "vi": r"Cả ${{ a }}$ lẫn ${{ b }}$ phải cao hơn hẳn ${{ c }}$, nên hãy xét kênh nhỏ hơn trong hai kênh: ở đây là ${{ least | num }} - {{ low | num }}$. Trắng và xám cho 0.",
}
HINTS = [
    {"en": "In {{ en }}, which channels are high, which low?", "vi": "Màu {{ vi }}: kênh nào cao, kênh nào thấp?"},
    {"en": "Two high channels: is one of them enough?", "vi": "Hai kênh cao: chỉ một kênh cao thì đã đủ chưa?"},
]
