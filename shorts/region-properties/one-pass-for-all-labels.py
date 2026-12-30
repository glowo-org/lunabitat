"""Measure per-label column bounds in one pass."""
KIND = "choice"
SECONDS = 20
SEED = "region-stats/one-pass-for-all-labels"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    samples = rng.permutation([2, 3, 5]).tolist()
    return {"columns": [samples[0], 4, samples[1], 1, samples[2]], "sample": samples, "right": "min(lo[k], x), max(hi[k], x)",
            "wrong": ["min(lo[k], x), x", "x, max(hi[k], x)", "min(lo[k], x), max(lo[k], x)"]}


def check(p):
    from itertools import permutations

    valid = []
    for code in [p["right"], *p["wrong"]]:
        outcomes = []
        for order in permutations(p["sample"]):
            lo, hi = [0, 99, 99], [0, -1, -1]
            for k, x in zip([1, 2, 1, 2, 1], [order[0], 4, order[1], 1, order[2]]):
                lo[k], hi[k] = eval(code, {"lo": lo, "hi": hi, "k": k, "x": x})
            outcomes.append((lo, hi))
        if all(result == ([0, 2, 1], [0, 5, 4]) for result in outcomes):
            valid.append(code)
    assert valid == [p["right"]]


ASK = {
    "en": "A scan sees labels `k = [1, 2, 1, 2, 1]` at columns `x = {{ columns }}`. Which update keeps each label's left and right bounds in any scan order? Initially `lo` is large and `hi` is −1.",
    "vi": "Một lượt quét đọc các nhãn `k = [1, 2, 1, 2, 1]` lần lượt tại các cột `x = {{ columns }}`. Cập nhật thế nào để có đúng biên trái và phải của hộp với mọi thứ tự quét? Ban đầu `lo` rất lớn, còn `hi` bằng −1.",
}
RIGHT = "`lo[k], hi[k] = {{ right }}`"
WRONG = [
    ("`lo[k], hi[k] = {{ wrong[0] }}`", {"en": "The last pixel can overwrite a larger right bound.", "vi": "Điểm ảnh cuối có thể ghi đè lên một biên phải lớn hơn."}),
    ("`lo[k], hi[k] = {{ wrong[1] }}`", {"en": "The last pixel can overwrite a smaller left bound.", "vi": "Điểm ảnh cuối có thể ghi đè lên một biên trái nhỏ hơn."}),
    ("`lo[k], hi[k] = {{ wrong[2] }}`", {"en": "The right update ignores the old right bound and can lose a larger column.", "vi": "Lệnh cập nhật biên phải bỏ qua biên phải cũ, nên có thể làm mất một chỉ số cột lớn hơn."}),
]
WHY = {
    "en": "Each label needs both of its running extremes. Update its left bound with the smaller column and its right bound with the larger one.",
    "vi": "Với mỗi nhãn, cần giữ cả hai biên đã tìm được. Cập nhật biên trái bằng cột nhỏ hơn, và biên phải bằng cột lớn hơn.",
}


HINTS = [
    {"en": "What can a later pixel overwrite?", "vi": "Điểm ảnh đến sau có thể ghi đè giá trị nào?"},
]
