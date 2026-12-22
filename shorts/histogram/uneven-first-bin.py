"""Count how many integer values fall into the first uneven bin."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    bins = int(rng.choice([3, 5, 6, 7, 9, 10, 12, 15]))
    width, remainder = divmod(256, bins)
    return {"bins": bins, "width": width, "remainder": remainder,
            "answer": width + int(remainder > 0)}


def check(p):
    counts = [0] * p["bins"]
    for value in range(256):
        counts[value * p["bins"] // 256] += 1
    assert counts[0] == p["answer"]
    assert p["width"] * p["bins"] + p["remainder"] == 256


ASK = {
    "en": "Use bin index `v * {{ bins }} // 256` for integer values from 0 to 255. Dividing 256 by {{ bins }} gives {{ width }} remainder {{ remainder }}. How many distinct values fall in bin 0?",
    "vi": "Dùng chỉ số khoảng (bin) `v * {{ bins }} // 256` cho các giá trị nguyên từ 0 đến 255. Chia 256 cho {{ bins }} được {{ width }} dư {{ remainder }}. Khoảng 0 chứa bao nhiêu giá trị khác nhau?",
}
ANSWER = "answer"
SLIPS = [
    ("width", {"en": "The values run from 0 to {{ width }}, and both ends count.", "vi": "Các giá trị chạy từ 0 đến {{ width }}, và cả hai đầu đều được tính."}),
]
WHY = {
    "en": "Bin 0 includes zero and every integer below 256 divided by {{ bins }}. That includes {{ width }}, because the division has a remainder.",
    "vi": "Khoảng 0 gồm số 0 và mọi số nguyên nhỏ hơn 256 chia cho {{ bins }}. Vì phép chia có dư nên {{ width }} vẫn thuộc khoảng 0.",
}
HINTS = [
    {"en": "Bin 0 needs `v * {{ bins }} // 256` to be 0. How large may `v * {{ bins }}` be for that?", "vi": "Muốn vào khoảng 0 thì `v * {{ bins }} // 256` phải bằng 0. Khi đó `v * {{ bins }}` được lớn tới đâu?"},
    {"en": "`v * {{ bins }}` must stay below 256. Is `v = {{ width }}` still small enough? When you count the values, do not forget 0.", "vi": "`v * {{ bins }}` phải nhỏ hơn 256. `v = {{ width }}` có còn đủ nhỏ không? Khi đếm các giá trị, đừng quên số 0."},
]
