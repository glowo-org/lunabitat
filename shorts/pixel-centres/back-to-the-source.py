"""Where the centre of an output pixel falls in the input."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        big, small = [(12, 4), (8, 4), (16, 4), (12, 6), (20, 4), (10, 5), (4, 8), (6, 12), (5, 10), (3, 12), (4, 16)][int(rng.integers(11))]
        i = int(rng.integers(1, min(small, 6)))
        scale = big / small
        x = (i + 0.5) * scale - 0.5
        if round(x, 3) == x:
            return {"n_in": big, "n_out": small, "i": i, "scale": scale, "answer": x, "corner": i * scale, "no_back": (i + 0.5) * scale}


def check(p):
    # both rows cover the same length: the centres are at the same fraction of it
    assert abs((p["i"] + 0.5) / p["n_out"] - (p["answer"] + 0.5) / p["n_in"]) < 1e-12


ASK = {
    "en": "A row of {{ n_in }} pixels is resized to {{ n_out }}, with half-pixel centres. At which input coordinate does the centre of output pixel {{ i }} lie? (Pixel 0 has its centre at 0.)",
    "vi": "Một hàng {{ n_in }} điểm ảnh được đổi cỡ thành {{ n_out }}, với tâm lệch nửa điểm ảnh. Tâm của điểm ảnh ra số {{ i }} nằm ở toạ độ nào của ảnh vào? (Điểm ảnh 0 có tâm tại 0.)",
}
ANSWER = "answer"
SLIPS = [
    ("corner", {"en": "That lines up the corners, not the centres: add half a pixel before scaling and take it off after.", "vi": "Cách đó căn theo góc, không theo tâm: cộng nửa điểm ảnh trước khi nhân tỉ lệ, rồi trừ đi sau đó."}),
    ("no_back", {"en": "Take the half pixel off again at the end.", "vi": "Cuối cùng phải trừ nửa điểm ảnh ra lại."}),
]
WHY = {
    "en": r"$({{ i }} + 0.5) \cdot {{ scale | num }} - 0.5 = {{ answer | num }}$: to the centre, scale, and back from the centre.",
    "vi": r"$({{ i }} + 0.5) \cdot {{ scale | num }} - 0.5 = {{ answer | num }}$: ra tới tâm, nhân tỉ lệ, rồi lùi từ tâm về.",
}
HINTS = [
    {"en": "Both rows are equally long. Measure from their left edge: how many input pixels away is the centre of output pixel {{ i }}?", "vi": "Hai hàng dài bằng nhau. Hãy đo từ mép trái: tâm của điểm ảnh ra số {{ i }} cách mép bao nhiêu điểm ảnh vào?"},
    {"en": "It is $({{ i }} + 0.5) \\cdot {{ scale | num }}$ from the left edge. But coordinate 0 is not the edge, it is the centre of input pixel 0.", "vi": "Nó cách mép trái $({{ i }} + 0.5) \\cdot {{ scale | num }}$. Nhưng toạ độ 0 không phải là mép, mà là tâm của điểm ảnh vào số 0."},
]
