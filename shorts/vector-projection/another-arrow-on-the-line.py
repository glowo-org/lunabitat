"""The same shadow, measured with another arrow on the same line."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        c, k = int(rng.choice([-6, -4, -3, -2, 2, 3, 4, 5, 6])), int(rng.choice([-5, -4, -3, -2, 2, 3, 4, 5]))
        t, times, squared = c / k, c * k, c / (k * k)
        if abs(t * 20 - round(t * 20)) < 1e-9 and abs(squared * 100 - round(squared * 100)) < 1e-9 and len({t, float(c), float(k), float(times), squared}) == 5 and abs(t) != 1:
            return {"c": c, "k": k, "t": t, "times": times, "squared": squared}


def check(p):
    import numpy as np

    # any d and any v with this projection: project v onto e = k d
    d, side = np.array([1.0, 2.0]), np.array([-2.0, 1.0])
    v, e = p["c"] * d + 3 * side, p["k"] * d
    assert np.isclose(v @ d / (d @ d), p["c"]) and np.isclose(v @ e / (e @ e), p["t"])


ASK = {
    "en": "The projection of $v$ onto $d$ is ${{ c }}\\,d$. Now take $e = {{ k }}\\,d$. The projection of $v$ onto $e$ is $t\\,e$. What is $t$?",
    "vi": "Hình chiếu của $v$ lên $d$ là ${{ c }}\\,d$. Bây giờ lấy $e = {{ k }}\\,d$. Hình chiếu của $v$ lên $e$ là $t\\,e$. Số $t$ bằng bao nhiêu?",
}
ANSWER = "t"
SLIPS = [
    ("c", {"en": "That is the number for $d$. The shadow stays the same, but $e$ is another arrow, so it needs another number.", "vi": "Đó là số ứng với $d$. Cái bóng vẫn như cũ, nhưng $e$ là mũi tên khác, nên cần một số khác."}),
    ("times", {"en": "You multiplied by ${{ k }}$. But ${{ times }}\\,e$ is ${{ c * k * k }}\\,d$, and the shadow is still ${{ c }}\\,d$.", "vi": "Bạn đã nhân với ${{ k }}$. Nhưng ${{ times }}\\,e$ bằng ${{ c * k * k }}\\,d$, còn cái bóng vẫn là ${{ c }}\\,d$."}),
    ("squared", {"en": "$e \\cdot e$ is {{ k * k }} times $d \\cdot d$, but $v \\cdot e$ also changes: it is ${{ k }}$ times $v \\cdot d$.", "vi": "$e \\cdot e$ gấp {{ k * k }} lần $d \\cdot d$, nhưng $v \\cdot e$ cũng đổi: nó bằng ${{ k }}$ lần $v \\cdot d$."}),
]
WHY = {
    "en": "Both arrows lie on the same line, so the projection is the same vector: $t\\,e = {{ c }}\\,d$. With $e = {{ k }}\\,d$ this gives $t = {{ t | num }}$.",
    "vi": "Hai mũi tên nằm trên cùng một đường thẳng, nên hình chiếu vẫn là cùng một vectơ: $t\\,e = {{ c }}\\,d$. Với $e = {{ k }}\\,d$ thì $t = {{ t | num }}$.",
}
HINTS = [
    {"en": "Does the projection itself change when you use another arrow on the same line?",
     "vi": "Khi dùng một mũi tên khác trên cùng đường thẳng, bản thân hình chiếu có thay đổi không?"},
    {"en": "The projection is still the vector ${{ c }}\\,d$. Write it as a multiple of $e = {{ k }}\\,d$.",
     "vi": "Hình chiếu vẫn là vectơ ${{ c }}\\,d$. Hãy viết nó thành một bội của $e = {{ k }}\\,d$."},
]
