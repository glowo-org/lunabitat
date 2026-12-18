"""How many bad pixels a median window can take."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    h, w = [int(v) for v in rng.choice([1, 3, 5, 7], 2)]
    while h * w < 5:
        h, w = [int(v) for v in rng.choice([1, 3, 5, 7], 2)]
    n = h * w
    return {"h": h, "w": w, "n": n, "answer": n // 2, "over": n // 2 + 1}


def check(p):
    good = lambda salt: sorted([255] * salt + [10] * (p["n"] - salt))[p["n"] // 2] == 10  # noqa: E731
    assert good(p["answer"]) and not good(p["answer"] + 1)


ASK = {
    "en": "A median filter with a ${{ h }} \\times {{ w }}$ window runs over a flat gray area with white specks. At most how many white pixels can one window hold and still give gray?",
    "vi": "Bộ lọc trung vị với cửa sổ ${{ h }} \\times {{ w }}$ chạy trên vùng xám phẳng có các đốm trắng. Một cửa sổ chứa được nhiều nhất bao nhiêu điểm trắng mà vẫn cho ra xám?",
}
ANSWER = "answer"
SLIPS = [("over", {"en": "With {{ over }} white pixels, white is the majority and the middle value is white.", "vi": "Với {{ over }} điểm trắng, trắng chiếm đa số và giá trị đứng giữa là trắng."})]
WHY = {
    "en": "The window has {{ n }} pixels. The middle one stays gray as long as gray is the majority: {{ answer }} white against {{ over }} gray.",
    "vi": "Cửa sổ có {{ n }} điểm ảnh. Giá trị đứng giữa vẫn xám khi xám còn chiếm đa số: {{ answer }} trắng và {{ over }} xám.",
}
HINTS = [
    {"en": "Sort the values of the window: first the gray ones, then the white ones. Where does the median stand?", "vi": "Sắp xếp các giá trị trong cửa sổ: xám trước, trắng sau. Trung vị đứng ở chỗ nào?"},
    {"en": "The window has {{ n }} pixels. The middle one is gray only while there is more gray than white.", "vi": "Cửa sổ có {{ n }} điểm ảnh. Giá trị đứng giữa chỉ là xám khi xám còn nhiều hơn trắng."},
]
