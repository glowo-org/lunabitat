'Find an image where zero padding changes the Sobel border response.'
KIND = 'choice'
SECONDS = 28
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
ALSO = ['boundary-handling']
COUNT = 8


def make(rng):
    side = str(rng.choice(["top", "bottom"]))
    a, b = rng.choice(range(1, 5), 2, replace=False).tolist()
    edge = [[a, 0, b], [0, a, b], [a, 0, 0]]
    # Three border rows have nonzero values. Hold the opposite Sobel row fixed
    # at the weighted sum [0, a, b], then test cancellation after edge padding.
    neighbor = [0, a, b]
    def image(row):
        return [row, neighbor, [0, 0, 0]] if side == "top" else [[0, 0, 0], neighbor, row]

    weighted = 2 * a + b
    return {"row": 0 if side == "top" else 2, "cases": [image(edge[i]) for i in (1, 0, 2)],
            "raw": weighted if side == "top" else -weighted, "edge": edge}


def check(p):
    import numpy as np

    y = p["row"]
    gy = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    got = []
    for case in p["cases"]:
        img = np.array(case)
        zero = (np.pad(img, 1)[y:y+3, 1:4] * gy).sum()
        extend = (np.pad(img, 1, mode="edge")[y:y+3, 1:4] * gy).sum()
        assert zero == p["raw"]
        got.append(extend)
    assert [x == 0 for x in got] == [True, False, False]


ASK = {
    'en': 'At row {{ row }}, column 1 (zero-based), which 3 × 3 image gives nonzero Sobel $g_y$ with `np.pad(I, 1)` but zero with `mode="edge"`?',
    'vi': 'Ở hàng {{ row }}, cột 1 (đánh số từ 0), ảnh `I` kích thước 3 × 3 nào cho Sobel $g_y$ khác 0 với `np.pad(I, 1)` nhưng bằng 0 với `mode="edge"`?',
}
RIGHT = "${{ cases[0] | tex }}$"
WRONG = [
    ("${{ cases[1] | tex }}$",
     {"en": "The border has the same values in a different order. Sobel weights the middle column twice.",
      "vi": "Hàng biên có cùng các giá trị nhưng khác thứ tự. Sobel tính cột giữa với trọng số gấp đôi."}),
    ("${{ cases[2] | tex }}$",
     {"en": "Copying that border adds too little to cancel the other row.",
      "vi": "Chép hàng biên này ra ngoài chưa đủ để triệt tiêu hàng kia."}),
]
WHY = {
    'en': 'With copied borders, the top and bottom rows in that window have equal weighted sums using $[1,2,1]$, so they cancel. With zero padding, the result is {{ raw }}.',
    'vi': 'Khi chép biên, hai hàng trên dưới của cửa sổ có tổng theo trọng số $[1,2,1]$ bằng nhau nên triệt tiêu. Khi đệm 0, kết quả là {{ raw }}.',
}

HINTS = [
    {'en': 'What changes outside the image when padding changes?', 'vi': 'Đổi cách đệm thì các giá trị ngoài ảnh đổi thế nào?'},
    {'en': 'What is the middle weight in each row?', 'vi': 'Trọng số ở giữa mỗi hàng là bao nhiêu?'},
]
