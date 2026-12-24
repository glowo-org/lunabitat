"""Index a cropped row using the cropped row's own origin."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    row = rng.permutation(8).tolist()
    start = int(rng.integers(1, 4))
    n = int(rng.integers(2, 4))
    indices = rng.choice(n, 2, replace=False).tolist()
    j = int(rng.integers(2))
    source = start + indices[j]
    return {"row": row, "start": start, "end": start + n, "indices": indices, "j": j,
            "source": source, "answer": row[source], "old_origin": row[indices[j]]}


def check(p):
    import numpy as np

    row = np.array(p["row"])
    crop = row[p["start"]:p["end"]]
    assert crop[p["indices"]][p["j"]] == p["answer"]
    assert row[p["indices"]][p["j"]] == p["old_origin"] != p["answer"]


ASK = {
    "en": "`a = {{ row }}` is a NumPy row. First set `crop = a[{{ start }}:{{ end }}]`. Then set `out = crop[{{ indices }}]`. What is `out[{{ j }}]`?",
    "vi": "`a = {{ row }}` là một hàng trong NumPy. Đặt `crop = a[{{ start }}:{{ end }}]`, rồi đặt `out = crop[{{ indices }}]`. `out[{{ j }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("old_origin", {"en": "That counts the index from the start of `a`. It counts from the start of `crop` here.", "vi": "Cách này đếm chỉ số từ đầu `a`. Ở đây phải đếm từ đầu `crop`."}),
]
WHY = {
    "en": "Index {{ indices[j] }} of the crop is index {{ start }} + {{ indices[j] }} = {{ source }} of the original row, which holds {{ answer }}.",
    "vi": "Chỉ số {{ indices[j] }} trong lát cắt ứng với chỉ số {{ start }} + {{ indices[j] }} = {{ source }} trong hàng ban đầu, có giá trị {{ answer }}.",
}
HINTS = [
    {"en": "Where is index 0 of `crop`?", "vi": "Chỉ số 0 của `crop` nằm ở đâu?"},
]
