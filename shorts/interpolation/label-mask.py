"""Choose a resizing rule that preserves the mask's class IDs."""
KIND = "choice"
SECONDS = 15
SEED = "nearest-interpolation/label-mask"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    lo = int(rng.integers(0, 5))
    step = int(rng.integers(1, 4))
    hi = lo + 2 * step
    return {"lo": lo, "hi": hi, "mid": (lo + hi) // 2}


def check(p):
    import numpy as np

    row = [p["lo"], p["hi"]]
    # The middle output centre of a 2-to-3 resize is equidistant from both input centres.
    assert int(round(np.interp(0.5, [0, 1], row))) == p["mid"] not in row
    # A 2-to-1 area resize averages two input pixels with equal area.
    assert int(round(np.mean(row))) == p["mid"] not in row
    picks = (2 * np.arange(3) + 1) * len(row) // 6
    assert set(np.take(row, picks)) <= set(row)


ASK = {
    "en": "A mask uses integer class IDs. For example, it can contain {{ lo }} and {{ hi }} but no {{ mid }}. Which resizing method guarantees that every output label is present in the input?",
    "vi": "Một mask dùng số nguyên làm nhãn lớp. Ví dụ, mask có thể chứa {{ lo }} và {{ hi }} mà không có {{ mid }}. Cách đổi kích thước nào bảo đảm mọi nhãn ở ảnh ra đều có trong ảnh vào?",
}
RIGHT = {"en": "nearest neighbour", "vi": "lấy điểm gần nhất (nearest)"}
WRONG = [
    ({"en": "bilinear interpolation, then rounding", "vi": "nội suy song tuyến tính rồi làm tròn"},
     {"en": "At a midpoint, bilinear can produce label {{ mid }} before rounding even begins.",
      "vi": "Ở chính giữa, nội suy song tuyến tính có thể cho nhãn {{ mid }} ngay trước khi làm tròn."}),
    ({"en": "average by pixel area, then round", "vi": "lấy trung bình theo diện tích điểm ảnh rồi làm tròn"},
     {"en": "Two labels covering equal areas can average to {{ mid }}, even if that label is absent.",
      "vi": "Hai nhãn chiếm diện tích bằng nhau có thể cho trung bình là {{ mid }}, dù nhãn đó không xuất hiện."}),
]
WHY = {
    "en": "Nearest neighbour copies a single input label at every output position. Mixing two IDs can create a third.",
    "vi": "Cách lấy điểm gần nhất chép một nhãn có sẵn vào mỗi vị trí đầu ra. Trộn hai mã nhãn có thể tạo ra mã thứ ba.",
}


HINTS = [
    {"en": "Class IDs at a boundary.", "vi": "Mã nhãn lớp ở chỗ giáp ranh."},
]
