"""Find the first stride that can hide a peak between valid windows."""
KIND = "number"
SECONDS = 20
SEED = "sliding-windows/rows-between-windows"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.integers(2, 6))
    return {"k": k, "h": 2 * k + int(rng.integers(3, 6)), "answer": k + 1, "late": k + 2}


def check(p):
    import numpy as np

    h, k = p["h"], p["k"]
    windows = np.lib.stride_tricks.sliding_window_view(np.eye(h), k, axis=1)
    hiding = []
    for s in range(1, h - k + 1):
        pooled = windows[:, ::s].max(axis=-1)
        last_end = (pooled.shape[1] - 1) * s + k
        if (pooled[:last_end].max(axis=1) == 0).any():
            hiding.append(s)
    assert min(hiding) == p["answer"]


ASK = {
    "en": "A {{ h }} × {{ k }} map is all zeros except for one 9. Use {{ k }} × {{ k }} max pooling with full windows only. What is the smallest stride that can hide the 9 in a gap between windows?",
    "vi": "Bản đồ {{ h }} × {{ k }} toàn số 0, trừ một ô số 9. Dùng max pooling {{ k }} × {{ k }} và chỉ lấy cửa sổ nằm trọn bên trong. Bước trượt nhỏ nhất để ô số 9 có thể lọt vào khe giữa hai cửa sổ là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "At this stride the windows touch, with no row between them.",
           "vi": "Với bước trượt này, hai cửa sổ nằm sát nhau, không chừa hàng nào ở giữa."}),
    ("late", {"en": "This leaves a gap, but a stride one smaller already leaves a row free.",
              "vi": "Bước này có chừa khe, nhưng giảm bước đi 1 thì vẫn chừa một hàng."}),
]
WHY = {
    "en": "A stride of {{ k }} makes consecutive windows touch. A stride of {{ answer }} leaves row {{ k }} (counting from 0) between the first two windows, so a 9 there never reaches the output.",
    "vi": "Bước {{ k }} làm hai cửa sổ liên tiếp nằm sát nhau. Bước {{ answer }} chừa hàng {{ k }} (đánh số từ 0) giữa hai cửa sổ đầu, nên số 9 ở hàng đó không xuất hiện ở đầu ra.",
}


HINTS = [
    {"en": "When do two windows just touch?", "vi": "Khi nào hai cửa sổ nằm sát nhau?"},
]
