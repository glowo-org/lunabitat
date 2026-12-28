"""The output pixels whose centres fall outside the first and last input centres."""
KIND = "multi"
SECONDS = 30
SEED = "pixel-centres/past-the-outer-centres"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    s, n = int(rng.choice([2, 4, 5])), int(rng.integers(3, 7))
    m = s * n
    at = lambda i: round((i + 0.5) / s - 0.5, 4)  # noqa: E731
    e = max(i for i in range(m) if at(i) < 0)  # the last one before the first input centre
    right, wrong = [e, m - 1 - e], [e + 1, m - 2 - e, m // 2]
    return {"s": s, "n_in": n, "n_out": m, "right": right, "right_at": [at(i) for i in right], "wrong": wrong, "wrong_at": [at(i) for i in wrong]}


def check(p):
    # in units of a tenth of an output pixel, from the left edge: no halves, no fractions
    s, n = 10 * p["s"], p["n_in"]
    first, last = s // 2, s * n - s // 2
    outside = lambda i: not first <= 10 * i + 5 <= last  # noqa: E731
    assert [outside(i) for i in p["right"] + p["wrong"]] == [True, True, False, False, False]
    assert len(set(p["right"] + p["wrong"])) == 5


ASK = {
    "en": "A row of {{ n_in }} pixels is enlarged to {{ n_out }}, with half-pixel centres. Some output pixels have their centre before the first input centre or after the last one. Which of these output pixels, counted from 0, do? Tick all.",
    "vi": "Một hàng {{ n_in }} điểm ảnh được phóng thành {{ n_out }}, với tâm lệch nửa điểm ảnh. Một số điểm ảnh ra có tâm nằm trước tâm đầu tiên hoặc sau tâm cuối cùng của ảnh vào. Đó là những điểm ảnh ra nào dưới đây (đếm từ 0)? Chọn tất cả.",
}
RIGHT = [{"en": "output pixel {{ right[%d] }}" % k, "vi": "điểm ảnh ra số {{ right[%d] }}" % k} for k in range(2)]
WRONG = [({"en": "output pixel {{ wrong[%d] }}" % k, "vi": "điểm ảnh ra số {{ wrong[%d] }}" % k},
          {"en": "Output pixel {{ wrong[%d] }} falls at {{ wrong_at[%d] | num }}. The input centres run from 0 to {{ n_in - 1 }}, so that is not outside." % (k, k),
           "vi": "Điểm ảnh ra số {{ wrong[%d] }} rơi vào {{ wrong_at[%d] | num }}. Các tâm của ảnh vào chạy từ 0 đến {{ n_in - 1 }}, nên chỗ đó không nằm ngoài." % (k, k)}) for k in range(3)]
WHY = {
    "en": r"Output pixel {{ right[0] }} falls at $\tfrac{ {{ right[0] }} + 0.5 }{ {{ s }} } - 0.5 = {{ right_at[0] | num }}$, before the first centre at 0.{% if right[0] %} Output pixel 0 lies even further out, but is not among the options.{% endif %} The other end mirrors this. Bilinear resizing clips such positions to the border pixel.",
    "vi": r"Điểm ảnh ra số {{ right[0] }} rơi vào $\tfrac{ {{ right[0] }} + 0.5 }{ {{ s }} } - 0.5 = {{ right_at[0] | num }}$, trước tâm đầu ở 0.{% if right[0] %} Điểm ảnh ra số 0 còn nằm xa hơn nữa, nhưng không có trong các lựa chọn.{% endif %} Đầu kia đối xứng y như vậy. Khi nội suy song tuyến tính (bilinear), các vị trí này được kéo về điểm ảnh ở biên.",
}
HINTS = [
    {"en": "Where does each output centre land?", "vi": "Mỗi tâm ra rơi vào đâu?"},
    {"en": "The first input centre is not at the edge.", "vi": "Tâm đầu tiên của ảnh vào không nằm ngay ở mép."},
]
