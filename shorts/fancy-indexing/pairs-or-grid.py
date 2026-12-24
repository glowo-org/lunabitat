"""Distinguish the output shape of paired indices from a row-column grid."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n = int(rng.integers(2, 9))
    grid = bool(rng.integers(2))
    code = "image[rows][:, cols]" if grid else "image[rows, cols]"
    pairs, cross, single = f"({n},)", f"({n}, {n})", f"({n}, 1)"
    return {"n": n, "grid": grid, "code": code, "answer": cross if grid else pairs,
            "other": pairs if grid else cross, "single": single}


def check(p):
    import numpy as np

    n = p["n"]
    image = np.arange(n * n).reshape(n, n)
    rows, cols = np.arange(n), np.arange(n - 1, -1, -1)
    actual = str(eval(p["code"], {"image": image, "rows": rows, "cols": cols}).shape)
    assert actual == p["answer"] and actual not in (p["other"], p["single"])


ASK = {
    "en": "`rows` and `cols` are one-dimensional arrays of {{ n }} valid indices into a 2D image. What is the shape of `{{ code }}`?",
    "vi": "`rows` và `cols` là hai mảng một chiều, mỗi mảng có {{ n }} chỉ số hợp lệ của ảnh 2D. `{{ code }}` có kích thước nào?",
}
RIGHT = "`{{ answer }}`"
WRONG = [
    ("`{{ other }}`", {
        "en": "{% if grid %}That pairs the lists. The second indexing here takes all chosen columns from each chosen row.{% else %}That takes every column from every row. These two index lists pair up entry by entry.{% endif %}",
        "vi": "{% if grid %}Cách này ghép theo cặp. Lần lấy chỉ số thứ hai ở đây lấy mọi cột đã chọn từ từng hàng đã chọn.{% else %}Cách này ghép mọi cột với mọi hàng. Hai mảng chỉ số ở đây ghép từng phần tử tương ứng.{% endif %}",
    }),
    ("`{{ single }}`", {"en": "This puts one value in a separate column for each row. Paired indexing gives a flat list and grid indexing takes all {{ n }} columns.", "vi": "Cách này đặt một giá trị vào một cột riêng cho mỗi hàng. Ghép theo cặp cho mảng một chiều, còn lấy theo lưới thì lấy đủ {{ n }} cột."}),
]
WHY = {
    "en": "{% if grid %}The first read keeps {{ n }} rows. The second keeps {{ n }} columns in each row, giving `{{ answer }}`.{% else %}The two lists give {{ n }} row–column pairs and one pixel per pair, giving `{{ answer }}`.{% endif %}",
    "vi": "{% if grid %}Lần đầu giữ {{ n }} hàng. Lần sau giữ {{ n }} cột trong mỗi hàng, được mảng `{{ answer }}`.{% else %}Hai mảng chỉ số tạo {{ n }} cặp hàng–cột, mỗi cặp cho một điểm ảnh, được mảng `{{ answer }}`.{% endif %}",
}
HINTS = [
    {"en": "One pair of brackets, or two in a row?", "vi": "Một cặp ngoặc vuông, hay hai cặp liên tiếp?"},
    {"en": "{% if grid %}What does `[:, cols]` keep from each row?{% else %}Two lists side by side: think of `zip`.{% endif %}", "vi": "{% if grid %}`[:, cols]` giữ lại gì trong mỗi hàng?{% else %}Hai danh sách đi song song: nghĩ đến `zip`.{% endif %}"},
]
