"""Find the value that cancels a middle Sobel weight with a corner weight."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    level = int(rng.integers(0, 4))
    bump = int(rng.integers(1, 4))
    patch = [[level, level, "v"], [level + bump, level, level], [level] * 3]
    return {"patch": patch, "level": level, "bump": bump, "answer": level + 2 * bump,
            "equal": level + bump}


def check(p):
    import numpy as np

    kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    window = np.array(p["patch"], dtype=object)
    hits = []
    for v in range(20):
        window[0, 2] = v
        if np.sum(window * kernel) == 0:
            hits.append(v)
    assert hits == [p["answer"]]


ASK = {
    "en": "What value of $v$ makes the horizontal Sobel component $g_x$ zero at the centre of this patch? $$ {{ patch | tex }} $$",
    "vi": "Với giá trị $v$ bằng bao nhiêu thì thành phần Sobel theo chiều ngang $g_x$ tại tâm vùng ảnh này bằng 0? $$ {{ patch | tex }} $$",
}
ANSWER = "answer"
SLIPS = [("equal", {"en": "The middle-left weight is twice as large in absolute value as the upper-right weight.", "vi": "Trọng số ở giữa bên trái có độ lớn gấp đôi trọng số ở góc trên bên phải."})]
WHY = {
    "en": "The middle-left pixel is {{ bump }} above the background {{ level }} and has weight −2. The upper-right pixel has weight +1, so it must be {{ 2 * bump }} above the background: $v = {{ answer }}$.",
    "vi": "Điểm giữa bên trái cao hơn nền {{ level }} một lượng {{ bump }} và có trọng số −2. Góc trên bên phải có trọng số +1, nên phải cao hơn nền {{ 2 * bump }}, tức $v = {{ answer }}$.",
}

HINTS = [
    {"en": "Corner weights and middle-row weights.", "vi": "Trọng số ở góc và ở hàng giữa."},
    {"en": "The same background level on both sides.", "vi": "Hai bên có cùng giá trị nền."},
]
