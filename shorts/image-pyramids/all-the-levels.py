"""Find the first Gaussian level within a finite pixel budget."""
KIND = "choice"
SECONDS = 25
SEED = "image-pyramid/all-the-levels"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    h = int(rng.choice([7, 9, 11]))
    w = int(rng.choice([7, 9, 11]))
    h1, w1 = (h + 1) // 2, (w + 1) // 2
    h2, w2 = (h1 + 1) // 2, (w1 + 1) // 2
    budget = int(rng.choice([h1 * w1, h1 * w1 - 1]))
    areas = [h * w, h1 * w1, h2 * w2]
    right = next(i for i, area in enumerate(areas) if area <= budget)
    return {"h": h, "w": w, "h1": h1, "w1": w1, "h2": h2, "w2": w2, "budget": budget,
            "right": right, "other": 3 - right}


def check(p):
    import numpy as np

    grid = np.zeros((p["h"], p["w"]))
    levels = [grid, grid[::2, ::2], grid[::4, ::4]]
    assert next(i for i, level in enumerate(levels) if level.size <= p["budget"]) == p["right"]
    assert levels[1].shape == (p["h1"], p["w1"])
    assert levels[2].shape == (p["h2"], p["w2"])


ASK = {
    "en": "Level 0 of a Gaussian pyramid is {{ h }} × {{ w }}. What is the first level with at most {{ budget }} pixels? Use the usual grid anchored at the top-left pixel.",
    "vi": "Mức 0 của kim tự tháp Gauss có kích thước {{ h }} × {{ w }}. Mức đầu tiên có tối đa {{ budget }} điểm ảnh là mức nào? Dùng lưới lấy mẫu bắt đầu từ điểm ảnh góc trên trái.",
}
RIGHT = "{{ right }}"
WRONG = [
    ("0", {"en": "Level 0 is the original image, which is already over budget.",
           "vi": "Mức 0 là ảnh gốc, đã vượt số điểm ảnh cho phép."}),
    ("{{ other }}", {
        "en": "{% if right == 1 %}That level fits too, but level 1 already meets the budget.{% else %}Rounding down on these odd dimensions drops valid samples. Level 1 is still over budget.{% endif %}",
        "vi": "{% if right == 1 %}Mức đó cũng đủ nhỏ, nhưng mức 1 đã đạt giới hạn.{% else %}Làm tròn xuống ở hai kích thước lẻ sẽ bỏ mất điểm lấy mẫu. Mức 1 vẫn chưa đủ nhỏ.{% endif %}",
    }),
]
WHY = {
    "en": "Level 1 is {{ h1 }} × {{ w1 }} because both odd dimensions round up. {% if right == 1 %}That already fits.{% else %}Level 2 is {{ h2 }} × {{ w2 }} and is the first to fit.{% endif %}",
    "vi": "Mức 1 có kích thước {{ h1 }} × {{ w1 }} vì cả hai kích thước lẻ đều làm tròn lên. {% if right == 1 %}Mức này vừa đạt giới hạn.{% else %}Mức 2 có kích thước {{ h2 }} × {{ w2 }} và là mức đầu tiên đạt giới hạn.{% endif %}",
}


HINTS = [
    {"en": "Sample centres along an odd-length side.", "vi": "Các tâm lấy mẫu dọc theo một cạnh có độ dài lẻ."},
]
