"""Trace a discarded impulse through the first value of a Gaussian pyramid."""
KIND = "number"
SECONDS = 25
ALSO = ['boundary-handling']
SEED = "image-pyramid/folded-at-the-border"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    v = 4 * int(rng.integers(1, 14))
    return {"v": v, "answer": 2 * v // 4, "once": v // 4, "discarded": 0}


def check(p):
    import numpy as np

    row = np.array([0, p["v"], 0, 0, 0, 0])
    k = np.array([1, 2, 1]) / 4
    first = np.convolve(np.pad(row, 1, mode="reflect"), k, mode="valid")[::2]
    early = np.convolve(np.pad(row[::2], 1, mode="reflect"), k, mode="valid")
    assert first[0] == p["answer"] and early[0] == p["discarded"]


ASK = {
    "en": "Make one level of a Gaussian pyramid from the row $(0, {{ v }}, 0, 0, 0, 0)$. Use blur weights $(1, 2, 1)/4$, reflect padding without repeating the edge, and even sample indices. Index from 0. What is the first output value?",
    "vi": "Tạo một tầng của kim tự tháp Gauss từ hàng $(0, {{ v }}, 0, 0, 0, 0)$. Dùng bộ lọc $(1, 2, 1)/4$, đệm phản chiếu không lặp điểm biên và lấy mẫu ở các chỉ số chẵn. Chỉ số bắt đầu từ 0. Giá trị đầu tiên của hàng ra là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("once", {"en": "The reflection also puts the bright value one tap to the left of the first pixel.",
              "vi": "Phép phản chiếu còn đặt giá trị sáng ngay bên trái điểm ảnh đầu tiên."}),
    ("discarded", {"en": "Dropping odd samples first would erase the bright value. In a Gaussian pyramid the blur comes first.",
                   "vi": "Bỏ mẫu lẻ trước sẽ xoá mất giá trị sáng. Kim tự tháp Gauss làm mờ trước."}),
]
WHY = {
    "en": "Blur first: the first window is $({{ v }}, 0, {{ v }})$ by reflection. Both neighbours contribute, giving {{ answer }} at the first kept sample.",
    "vi": "Làm mờ trước: nhờ phản chiếu, cửa sổ đầu tiên là $({{ v }}, 0, {{ v }})$. Cả hai điểm bên cạnh đều góp vào giá trị {{ answer }} của mẫu đầu tiên được giữ.",
}

HINTS = [
    {"en": "When could the bright pixel disappear?", "vi": "Điểm ảnh sáng có thể mất ở bước nào?"},
    {"en": "What reflects just outside the row?", "vi": "Điểm nào phản chiếu ra ngay ngoài mép hàng?"},
]
