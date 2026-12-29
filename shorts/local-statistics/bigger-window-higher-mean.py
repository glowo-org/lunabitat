"""Decide whether expanding a window raises its mean."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

OUTCOMES = ["lower", "same", "higher"]
LABELS = {
    "en": {"lower": "It falls.", "same": "It stays the same.", "higher": "It rises."},
    "vi": {"lower": "Giảm.", "same": "Giữ nguyên.", "higher": "Tăng."},
}


def make(rng):
    old = int(rng.integers(2, 6))
    diff = int(rng.choice([-1, 0, 1]))
    right = OUTCOMES[diff + 1]
    order = [right] + [label for label in OUTCOMES if label != right]
    return {"old": old, "added": old + diff, "order": order,
            **{lang: [labels[tag] for tag in order] for lang, labels in LABELS.items()}}


def check(p):
    import numpy as np

    old = np.full((3, 3), p["old"])
    expanded = np.pad(old, 1, constant_values=p["added"])
    claims = {"lower": expanded.mean() < old.mean(), "same": expanded.mean() == old.mean(),
              "higher": expanded.mean() > old.mean()}
    assert [claims[tag] for tag in p["order"]] == [True, False, False]


ASK = {
    "en": "A box filter window has mean {{ old }}. You increase its radius, keeping its centre fixed. The newly included pixels have mean {{ added }}. What happens to the window mean?",
    "vi": "Một cửa sổ của bộ lọc hộp có giá trị trung bình {{ old }}. Bạn tăng bán kính và giữ nguyên tâm. Các điểm ảnh mới lọt vào cửa sổ có giá trị trung bình {{ added }}. Giá trị trung bình của cửa sổ thay đổi thế nào?",
}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [
    ({"en": "{{ en[%d] }}" % i, "vi": "{{ vi[%d] }}" % i},
     {"en": "The new group pulls the mean toward {{ added }}, starting from {{ old }}. Equal group means leave it unchanged.",
      "vi": "Nhóm mới kéo trung bình từ {{ old }} về phía {{ added }}. Nếu hai nhóm có cùng trung bình thì giá trị đó giữ nguyên."})
    for i in range(1, 3)
]
WHY = {
    "en": "The new mean combines the old mean {{ old }} with the added pixels' mean {{ added }}, weighted by their pixel counts.",
    "vi": "Giá trị trung bình mới gộp trung bình cũ {{ old }} với trung bình {{ added }} của nhóm mới, theo số điểm ảnh của mỗi nhóm.",
}

HINTS = [
    {"en": "A mean made from two groups.", "vi": "Giá trị trung bình khi gộp hai nhóm."},
]
