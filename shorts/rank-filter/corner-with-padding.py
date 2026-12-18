"""A median at the image corner with replicate padding."""
ALSO = ["border-handling"]
KIND = "number"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b, c, d = [int(v) for v in rng.choice(range(1, 10), 4, replace=False)]
        window = sorted([a] * 4 + [b] * 2 + [c] * 2 + [d])
        if window[4] != a:
            return {"corner": [[a, b], [c, d]], "a": a, "b": b, "c": c, "d": d, "answer": window[4], "sorted": window}


def check(p):
    import numpy as np

    image = np.pad(np.array(p["corner"]), ((0, 3), (0, 3)), constant_values=50)
    assert np.median(np.pad(image, 1, mode="edge")[:3, :3]) == p["answer"]


ASK = {
    "en": r"The top left corner of an image is ${{ corner | tex }}$. With replicate padding, what does a $3 \times 3$ median give for the corner pixel {{ a }}?",
    "vi": r"Góc trên bên trái của một ảnh là ${{ corner | tex }}$. Với đệm lặp biên (replicate), bộ lọc trung vị $3 \times 3$ cho điểm ở góc, {{ a }}, giá trị nào?",
}
ANSWER = "answer"
SLIPS = [("a", {"en": "{{ a }} fills 4 of the 9 places. That is not yet a majority, so the order decides.", "vi": "{{ a }} chiếm 4 trong 9 chỗ. Chưa phải đa số, nên phải xét thứ tự."})]
WHY = {
    "en": "The padding repeats {{ a }} four times and {{ b }} and {{ c }} twice each; {{ d }} comes once. Sorted: ${{ sorted | join(', ') }}$, and the fifth is {{ answer }}.",
    "vi": "Phần đệm lặp {{ a }} bốn lần, {{ b }} và {{ c }} mỗi số hai lần; {{ d }} có một lần. Sắp xếp lại: ${{ sorted | join(', ') }}$, số thứ năm là {{ answer }}.",
}
HINTS = [
    {"en": "Part of the window hangs over the edge of the image. Replicate padding puts the nearest image pixel there. Which nine values are in the window?", "vi": "Một phần cửa sổ nằm ra ngoài ảnh. Đệm lặp biên điền vào đó điểm ảnh gần nhất của ảnh. Chín giá trị trong cửa sổ là gì?"},
    {"en": "The window holds {{ a }} four times, {{ b }} and {{ c }} twice each, and {{ d }} once. Sort them and take the fifth.", "vi": "Cửa sổ có {{ a }} bốn lần, {{ b }} và {{ c }} mỗi số hai lần, và {{ d }} một lần. Sắp xếp lại rồi lấy số thứ năm."},
]
