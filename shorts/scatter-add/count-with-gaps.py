"""Read a bincount result with gaps and repeated indices."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    repeated, single = rng.choice([0, 1, 2, 3], 2, replace=False).tolist()
    idx = rng.permutation([repeated, repeated, single, 4]).tolist()
    counts = [idx.count(i) for i in range(5)]
    return {"idx": idx, "counts": counts, "present": [int(c > 0) for c in counts],
            "compact": [c for c in counts if c],
            "first": [counts[i] for i in dict.fromkeys(idx)] + [0, 0]}


def check(p):
    import numpy as np

    counts = np.bincount(p["idx"])
    assert counts.tolist() == p["counts"]
    assert all(counts.tolist() != p[wrong] for wrong in ("present", "compact", "first"))


ASK = {
    "en": "These pixels have bin indices [{{ idx | join(', ') }}]. What does `np.bincount` return?",
    "vi": "Các điểm ảnh có chỉ số khoảng (bin) [{{ idx | join(', ') }}]. `np.bincount` trả về mảng nào?",
}
RIGHT = "[{{ counts | join(', ') }}]"
WRONG = [
    ("[{{ present | join(', ') }}]", {"en":"Counting only presence loses the extra pixel at the repeated index.","vi":"Chỉ ghi nhận có hay không thì bỏ sót điểm ảnh ở chỉ số lặp."}),
    ("[{{ compact | join(', ') }}]", {"en":"A missing index still has a position with count zero.","vi":"Chỉ số không xuất hiện vẫn có một vị trí với số đếm bằng 0."}),
    ("[{{ first | join(', ') }}]", {"en":"That follows the order the indices first appear. An index is the output position.","vi":"Cách này xếp theo thứ tự xuất hiện. Mỗi chỉ số phải là vị trí tương ứng trong mảng kết quả."}),
]
WHY = {
    "en": "Output position `j` counts all occurrences of index `j`, including zero when the index never occurs.",
    "vi": "Vị trí `j` đếm mọi lần chỉ số `j` xuất hiện, kể cả khi số đếm bằng 0.",
}
HINTS = [
    {"en": "A bin index says where in the result a pixel is counted. What does the first place of the result, place 0, count?", "vi": "Chỉ số khoảng cho biết điểm ảnh được đếm ở vị trí nào trong kết quả. Vị trí đầu tiên, vị trí 0, đếm cái gì?"},
    {"en": "Go through the places 0, 1, 2, 3, 4 and count how often each number occurs in the list. A number that is missing keeps its place.", "vi": "Đi lần lượt qua các vị trí 0, 1, 2, 3, 4 và đếm mỗi số xuất hiện mấy lần trong dãy. Số không xuất hiện vẫn giữ chỗ của nó."},
]
