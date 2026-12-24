"""One array of row indices selects complete rows, including repeats."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    h, w = rng.choice([2, 3, 4, 5, 6], 2, replace=False).tolist()
    n = int(rng.choice([i for i in range(2, 7) if i not in (h, w)]))
    indices = rng.integers(0, h, n).tolist()
    indices[-1] = indices[0]
    return {"h": h, "w": w, "indices": indices, "n": len(indices),
            "unique": len(set(indices)), "shape": (len(indices), w)}


def check(p):
    import numpy as np

    image = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])
    expected = [image[i].tolist() for i in p["indices"]]
    gathered = image[p["indices"]]
    assert gathered.tolist() == expected and gathered.shape == tuple(p["shape"])
    assert gathered.shape not in [(p["h"], p["n"]), (p["unique"], p["w"]), (p["n"],)]


ASK = {
    "en": "`image` has shape `({{ h }}, {{ w }})`. What is the shape of `image[{{ indices }}]`?",
    "vi": "`image` có kích thước `({{ h }}, {{ w }})`. `image[{{ indices }}]` có kích thước nào?",
}
RIGHT = "`({{ shape | join(', ') }})`"
WRONG = [
    ("`({{ h }}, {{ n }})`", {"en": "That would select columns. One index list in this position selects rows.", "vi": "Kích thước đó ứng với việc chọn cột. Danh sách chỉ số đặt ở đây chọn hàng."}),
    ("`({{ unique }}, {{ w }})`", {"en": "That keeps each selected row only once. Repeating an index repeats its row.", "vi": "Cách này chỉ giữ mỗi hàng được chọn một lần. Chỉ số lặp thì hàng cũng lặp."}),
    ("`({{ n }},)`", {"en": "The indices select whole rows, each still {{ w }} pixels wide.", "vi": "Mỗi chỉ số chọn cả một hàng và hàng đó vẫn rộng {{ w }} điểm ảnh."}),
]
WHY = {
    "en": "The {{ n }} indices select {{ n }} rows in their given order. Each row still has {{ w }} columns.",
    "vi": "{{ n }} chỉ số chọn {{ n }} hàng theo đúng thứ tự đã cho. Mỗi hàng vẫn có {{ w }} cột.",
}
HINTS = [
    {"en": "One index list: which axis does it pick?", "vi": "Chỉ một danh sách chỉ số: nó chọn theo trục nào?"},
    {"en": "And an index that appears twice?", "vi": "Còn một chỉ số xuất hiện hai lần thì sao?"},
]
