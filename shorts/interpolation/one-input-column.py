"""Choose the column-index array for a one-column input."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    width = int(rng.integers(2, 8))
    right = [((2 * i + 1) * 1) // (2 * width) for i in range(width)]
    return {"width": width, "right": right, "ones": [1] * width, "out_indices": list(range(width))}


def check(p):
    import numpy as np

    centres = (np.arange(p["width"]) + 0.5) / p["width"]
    inside = np.searchsorted([1], centres).tolist()
    assert [p[tag] == inside for tag in ("right", "ones", "out_indices")] == [True, False, False]


ASK = {
    "en": "Nearest neighbour widens a one-column image to {{ width }} columns. The column-index list gives the input column to copy at each output column. What is the list? Count from 0.",
    "vi": "Dùng láng giềng gần nhất để tăng ảnh từ một cột lên {{ width }} cột. Mỗi phần tử trong danh sách cho biết cột đầu vào mà cột đầu ra tương ứng sẽ chép. Danh sách đó là gì? Đếm từ 0.",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ ones }}`", {"en": "The single input column is numbered 0.", "vi": "Cột duy nhất của ảnh đầu vào có chỉ số 0."}),
    ("`{{ out_indices }}`", {"en": "Those are output column indices. Every entry must name a column in the input.", "vi": "Đó là các chỉ số cột đầu ra. Mỗi phần tử phải chỉ đến một cột đầu vào."}),
]
WHY = {
    "en": "All {{ width }} output centres lie within the one input column. They all read column 0.",
    "vi": "Cả {{ width }} tâm đầu ra đều nằm trong cột đầu vào duy nhất, nên tất cả chép cột 0.",
}

HINTS = [
    {"en": "What can each index point to?", "vi": "Mỗi chỉ số có thể trỏ đến cột nào?"},
]
