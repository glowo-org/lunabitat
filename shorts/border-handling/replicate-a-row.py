"""Extend both ends of a row by repeating the nearest pixel."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a, b, c = rng.choice(range(1, 10), 3, replace=False).tolist()
    return {"row": [a, b, c], "edge": [a, a, b, c, c], "reflect": [b, a, b, c, b],
            "wrap": [c, a, b, c, a], "zero": [0, a, b, c, 0]}


def check(p):
    import numpy as np

    modes = ("edge", "reflect", "wrap", "zero")
    for key in modes:
        assert np.pad(p["row"], 1, mode="constant" if key == "zero" else key).tolist() == p[key]
    assert len({tuple(p[key]) for key in modes}) == len(modes)


ASK = {
    "en": "Add one pixel at each end of [{{ row | join(', ') }}] with replicate padding. What is the padded row?",
    "vi": "Đệm lặp biên một điểm ảnh ở mỗi đầu hàng [{{ row | join(', ') }}]. Hàng sau khi đệm là hàng nào?",
}
RIGHT = "[{{ edge | join(', ') }}]"
WRONG = [
    ("[{{ reflect | join(', ') }}]", {"en":"That reflects across the edge without repeating the edge pixel.","vi":"Đó là đệm phản chiếu không lặp điểm biên."}),
    ("[{{ wrap | join(', ') }}]", {"en":"That takes values from the opposite end of the row.","vi":"Cách này lấy giá trị từ đầu bên kia của hàng."}),
    ("[{{ zero | join(', ') }}]", {"en":"Zero padding fills with zeros, while replicate padding copies the closest pixel.","vi":"Đệm 0 điền số 0. Đệm lặp biên sao chép điểm ảnh gần nhất."}),
]
WHY = {
    "en": "Each new position copies the closest pixel of the original row.",
    "vi": "Mỗi vị trí mới sao chép điểm ảnh gần nhất trong hàng ban đầu.",
}
HINTS = [
    {"en": "Replicate padding looks only at the edge of the row. Which value stands right next to each new position?", "vi": "Đệm lặp biên chỉ nhìn vào điểm ảnh ở mép. Ngay cạnh mỗi vị trí mới là giá trị nào?"},
]
