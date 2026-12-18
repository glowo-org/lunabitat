"""The median of a 3 by 3 window."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        base = int(rng.integers(3, 8))
        near = [base + int(v) for v in rng.integers(-2, 3, 9)]
        for k in rng.choice(9, 2, replace=False):  # salt and pepper
            near[int(k)] = int(rng.choice([0, 99]))
        w = [near[0:3], near[3:6], near[6:9]]
        median, centre = sorted(near)[4], w[1][1]
        if median != centre:
            return {"w": w, "answer": median, "centre": centre, "sorted": sorted(near)}


def check(p):
    flat = [v for r in p["w"] for v in r]
    assert sum(v < p["answer"] for v in flat) <= 4 and sum(v > p["answer"] for v in flat) <= 4 and p["answer"] in flat


ASK = {
    "en": r"A median filter looks at the window ${{ w | tex }}$. What does the centre pixel become?",
    "vi": r"Bộ lọc trung vị nhìn vào cửa sổ ${{ w | tex }}$. Điểm ảnh ở giữa trở thành bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("centre", {"en": "That is the pixel as it was. The median is the middle of the sorted values, not of the window.", "vi": "Đó là giá trị cũ. Trung vị đứng giữa dãy đã sắp xếp, không phải giữa cửa sổ."})]
WHY = {
    "en": "Sorted: ${{ sorted | join(', ') }}$. The fifth of nine is {{ answer }}. A 0 or a 99 from the noise lands at an end of the row, where it does no harm.",
    "vi": "Sắp xếp lại: ${{ sorted | join(', ') }}$. Số thứ năm trong chín số là {{ answer }}. Số 0 hay 99 do nhiễu đều bị dồn về một đầu của dãy, nên không gây hại.",
}
HINTS = [
    {"en": "The median is the middle value of a list, not the middle of the window. What do you have to do with the nine values first?", "vi": "Trung vị là giá trị đứng giữa của một dãy, không phải ở giữa cửa sổ. Trước hết phải làm gì với chín giá trị?"},
    {"en": "Count up from the smallest value, equal ones too. Stop at the fifth: it has four before it and four after it.", "vi": "Đếm từ giá trị nhỏ nhất lên, các giá trị bằng nhau cũng đếm đủ. Dừng ở số thứ năm: trước nó có bốn số, sau nó có bốn số."},
]
