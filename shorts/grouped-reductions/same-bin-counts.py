"""Recognise which changes to repeated indices preserve bin counts."""
KIND = "multi"
SECONDS = 20
SEED = "scatter-add/same-bin-counts"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    first, second, third = rng.choice(range(1, 7), 3, replace=False).tolist()
    return {"a": first, "b": second, "idx": [first, second, first],
            "moves": [[second, first, first], [first, first, second], [first, second, second], [first, second, third]]}


def check(p):
    import numpy as np

    bins = max(p["idx"]) + 1
    expected = np.bincount(p["idx"], minlength=bins)
    matches = [i for i, moved in enumerate(p["moves"])
               if np.array_equal(np.bincount(moved, minlength=bins), expected)]
    assert matches == [0, 1]


ASK = {
    "en": "A histogram is built from the bin index of each pixel, here [{{ idx | join(', ') }}]. Which lists of indices give exactly the same count in every bin? Tick all.",
    "vi": "Biểu đồ tần suất (histogram) được đếm từ chỉ số khoảng (bin) của từng điểm ảnh, ở đây là [{{ idx | join(', ') }}]. Những dãy chỉ số nào cho đúng cùng số đếm ở mọi khoảng? Chọn tất cả.",
}
RIGHT = [
    "[{{ moves[0] | join(', ') }}]",
    "[{{ moves[1] | join(', ') }}]",
]
WRONG = [
    ("[{{ moves[2] | join(', ') }}]", {"en":"This repeats {{ b }} instead of {{ a }}, so the two bin counts swap.","vi":"Dãy này lặp {{ b }} thay vì {{ a }}, nên số đếm của hai khoảng đổi chỗ."}),
    ("[{{ moves[3] | join(', ') }}]", {"en":"Replacing the repeated {{ a }} with another index moves one count to a different bin.","vi":"Thay chỉ số {{ a }} lặp lại bằng chỉ số khác sẽ chuyển một lượt đếm sang khoảng khác."}),
]
WHY = {
    "en": "Only how often each index occurs matters. Reading the same indices in a different order does not change the counts.",
    "vi": "Số đếm chỉ phụ thuộc vào số lần mỗi chỉ số xuất hiện. Đổi thứ tự đọc vẫn cho cùng kết quả.",
}
HINTS = [
    {"en": "What does a histogram forget?", "vi": "Biểu đồ tần suất không nhớ điều gì?"},
]
