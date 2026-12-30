"""Choose the finest pyramid grid that fits a displacement search."""
KIND = "choice"
SECONDS = 25
SEED = "image-pyramid/step-at-a-level"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    scale = int(rng.choice([2, 4]))
    radius = int(rng.choice([2, 3, 4]))
    start = scale * int(rng.choice([1, 2]))
    shift = scale * radius
    end = start + shift
    right = next(l for l in range(3) if start % (2 ** l) == end % (2 ** l) == 0 and shift <= radius * (2 ** l))
    return {"start": start, "end": end, "shift": shift, "radius": radius,
            "right": right, "other": 3 - right, "scale": scale, "aligned2": start % 4 == end % 4 == 0}


def check(p):
    grid = list(range(31))
    good = []
    for level in range(3):
        if p["start"] in grid and p["end"] in grid:
            delta = grid.index(p["end"]) - grid.index(p["start"])
            if delta <= p["radius"]:
                good.append(level)
        grid = grid[::2]
    assert min(good) == p["right"]
    assert p["aligned2"] == (p["start"] in range(0, 31, 4) and p["end"] in range(0, 31, 4))


ASK = {
    "en": "A point moves from column {{ start }} to {{ end }} at level 0. At which finest Gaussian pyramid level do both columns land on sample centres and fit a {{ radius }}-pixel search to the right? Count columns from 0.",
    "vi": "Một điểm đi từ cột {{ start }} sang cột {{ end }} ở mức 0. Mức nào của kim tự tháp Gauss giữ ảnh lớn nhất mà cả hai cột vẫn trùng tâm lấy mẫu và độ dời không quá {{ radius }} điểm ảnh? Đánh số cột từ 0.",
}
RIGHT = "{{ right }}"
WRONG = [
    ("0", {"en": "The motion is {{ shift }} original pixels, beyond the search limit.",
           "vi": "Độ dời ở ảnh gốc là {{ shift }} điểm ảnh, vượt giới hạn tìm kiếm."}),
    ("{{ other }}", {
        "en": "{% if right == 2 %}Level 1 still sees a motion of {{ 2 * radius }} pixels.{% elif not aligned2 %}At level 2, at least one column falls between sample centres.{% else %}Level 2 fits too, but level 1 already meets the search limit and keeps a larger image.{% endif %}",
        "vi": "{% if right == 2 %}Ở mức 1, độ dời vẫn là {{ 2 * radius }} điểm ảnh.{% elif not aligned2 %}Ở mức 2, ít nhất một cột nằm giữa hai tâm lấy mẫu.{% else %}Mức 2 cũng được, nhưng mức 1 đã đủ để tìm và giữ ảnh lớn hơn.{% endif %}",
    }),
]
WHY = {
    "en": "At level {{ right }}, the centres are {{ scale }} original columns apart and both columns are on that grid. The motion becomes {{ shift }} / {{ scale }} = {{ radius }} pixels, just within the search.",
    "vi": "Ở mức {{ right }}, hai tâm kề nhau cách {{ scale }} cột ảnh gốc và cả hai cột đều nằm trên lưới đó. Độ dời còn {{ shift }} / {{ scale }} = {{ radius }} điểm ảnh, vừa đủ để tìm.",
}


HINTS = [
    {"en": "Spacing between sample centres at each level.", "vi": "Khoảng cách giữa các tâm lấy mẫu ở từng mức."},
    {"en": "Search distance in which level's pixels?", "vi": "Độ dời tính theo điểm ảnh của mức nào?"},
]
