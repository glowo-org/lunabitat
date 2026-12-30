"""Distinguish repeated-index updates from an overwrite or short count."""
KIND = "choice"
SECONDS = 25
SEED = "scatter-add/same-bin-counts"
COMPOSER = "GPT-6.2 Sol"

UPDATES = [
    "np.add.at(counts, idx, 1)",
    "counts[idx] += 1",
    "counts = np.bincount(idx, minlength=len(counts))",
    "counts += np.bincount(idx)",
]


def make(rng):
    idx = rng.choice([0, 1, 2], 2, replace=False).tolist()
    repeated, single = idx
    idx.insert(int(rng.integers(3)), repeated)
    start = rng.integers(1, 4, size=4).tolist()
    target = start.copy()
    target[repeated] += 2
    target[single] += 1
    return {"idx": idx, "start": start, "target": target}


def check(p):
    import numpy as np

    good = []
    for expr in UPDATES:
        scope = {"np": np, "counts": np.array(p["start"]), "idx": np.array(p["idx"])}
        try:
            exec(expr, scope)
        except ValueError:
            continue
        if scope["counts"].tolist() == p["target"]:
            good.append(expr)
    assert good == [UPDATES[0]]


ASK = {
    "en": "The NumPy array `counts` holds {{ start }}. The next pixels have bin indices `idx = {{ idx }}`. Which update accumulates all these pixels into the existing four bins?",
    "vi": "Mảng NumPy `counts` đang chứa {{ start }}. Các điểm ảnh mới có chỉ số khoảng `idx = {{ idx }}`. Lệnh nào cộng dồn đủ các điểm ảnh này vào bốn khoảng hiện có?",
}
RIGHT = "`" + UPDATES[0] + "`"
WRONG = [
    ("`" + UPDATES[1] + "`", {"en": "Fancy indexing writes the same increment back at a repeated index, so it counts that bin only once.", "vi": "Lập chỉ số bằng mảng ghi lại cùng một giá trị ở chỉ số lặp, nên khoảng đó chỉ được tăng một lần."}),
    ("`" + UPDATES[2] + "`", {"en": "This replaces the previous counts with counts from the new pixels only.", "vi": "Cách này thay số đếm cũ bằng số đếm chỉ từ các điểm ảnh mới."}),
    ("`" + UPDATES[3] + "`", {"en": "Without a minimum length the count array ends before the empty last bin.", "vi": "Khi không đặt độ dài tối thiểu, mảng số đếm kết thúc trước khoảng trống cuối cùng."}),
]
WHY = {
    "en": "`np.add.at` increments once for every occurrence of an index, starting from the existing counts. The result is {{ target }}.",
    "vi": "`np.add.at` bắt đầu từ số đếm hiện có và tăng một lần cho mỗi lần chỉ số xuất hiện. Kết quả là {{ target }}.",
}


HINTS = [
    {"en": "The bin that appears twice.", "vi": "Khoảng có chỉ số xuất hiện hai lần."},
    {"en": "The old counts and the unused last bin.", "vi": "Số đếm cũ và khoảng cuối không nhận thêm điểm ảnh."},
]
