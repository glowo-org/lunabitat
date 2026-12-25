"""The line that breaks a blur in two passes."""
KIND = "line"
SECONDS = 30
SEED = "separable-filter/wrong-axis"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_CODE = [
    'p = np.pad(image, ((0, 0), (r, r)), mode="reflect")',
    "a = sum(k[i] * p[:, i : i+w] for i in range(2*r + 1))",
    'p = np.pad(a, ((r, r), (0, 0)), mode="reflect")',
    "b = sum(k[i] * p[i : i+h, :] for i in range(2*r + 1))",
]
BUGS = {
    "pad_rows": (0, 'p = np.pad(image, ((r, r), (0, 0)), mode="reflect")'),
    "first_axis": (1, "a = sum(k[i] * p[i : i+h, :] for i in range(2*r + 1))"),
    "first_short": (1, "a = sum(k[i] * p[:, i : i+w] for i in range(r + 1))"),
    "restart": (2, 'p = np.pad(image, ((r, r), (0, 0)), mode="reflect")'),
    "pad_cols": (2, 'p = np.pad(a, ((0, 0), (r, r)), mode="reflect")'),
    "same_axis": (3, "b = sum(k[i] * p[:, i : i+w] for i in range(2*r + 1))"),
}
COUNT = 6


def make(rng):
    slip = str(rng.choice(list(BUGS)))
    bad, line = BUGS[slip]
    return {"lines": [line if i == bad else c for i, c in enumerate(RIGHT_CODE)], "bad": bad, "slip": slip}


def check(p):
    import numpy as np

    rng = np.random.default_rng(4)
    image, k, r, h, w = rng.random((8, 9)), rng.random(5), 2, 8, 9

    def works(lines):
        scope = {"np": np, "image": image, "k": k, "r": r, "h": h, "w": w}
        try:
            exec("\n".join(lines), scope)
        except ValueError:  # shapes that do not match
            return False
        return scope["b"].shape == want.shape and np.allclose(scope["b"], want)

    padded, K = np.pad(image, r, mode="reflect"), np.outer(k, k)  # the 2D kernel in one go
    want = np.array([[(padded[y:y + 5, x:x + 5] * K).sum() for x in range(w)] for y in range(h)])
    assert not works(p["lines"])
    repairs = [i for i, c in enumerate(RIGHT_CODE) if works(p["lines"][:i] + [c] + p["lines"][i + 1:])]
    assert repairs == [p["bad"]]


ASK = {
    "en": "This should blur an `h` × `w` image, first along the rows (`a`), then along the columns (`b`). The 1D kernel `k` has `2*r + 1` weights. Which line is wrong?",
    "vi": "Đoạn này phải làm mờ một ảnh `h` × `w`, trước theo hàng (`a`), rồi theo cột (`b`). Kernel 1D `k` có `2*r + 1` trọng số. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "{% if slip == 'pad_rows' %}A pass along the rows needs extra columns, left and right: `((0, 0), (r, r))`.{% elif slip == 'first_axis' %}A pass along the rows shifts the columns: `p[:, i : i+w]`.{% elif slip == 'first_short' %}The kernel reaches `r` pixels to both sides, so there are `2*r + 1` weights to add.{% elif slip == 'restart' %}The second pass must go on from `a`. Starting from `image` again throws the first pass away.{% elif slip == 'pad_cols' %}A pass along the columns needs extra rows, above and below: `((r, r), (0, 0))`.{% else %}This runs along the rows again. A pass along the columns shifts the rows: `p[i : i+h, :]`.{% endif %}",
    "vi": "{% if slip == 'pad_rows' %}Lượt theo hàng cần thêm cột ở bên trái và bên phải: `((0, 0), (r, r))`.{% elif slip == 'first_axis' %}Lượt theo hàng thì phải dịch theo cột: `p[:, i : i+w]`.{% elif slip == 'first_short' %}Kernel với ra `r` điểm ảnh về cả hai phía, nên phải cộng đủ `2*r + 1` trọng số.{% elif slip == 'restart' %}Lượt sau phải làm tiếp từ `a`. Bắt đầu lại từ `image` là bỏ mất lượt đầu.{% elif slip == 'pad_cols' %}Lượt theo cột cần thêm hàng ở phía trên và phía dưới: `((r, r), (0, 0))`.{% else %}Dòng này lại chạy theo hàng. Lượt theo cột thì phải dịch theo hàng: `p[i : i+h, :]`.{% endif %}",
}
HINTS = [
    {"en": "Each pass: along which axis are the neighbours?", "vi": "Mỗi lượt: các điểm lân cận nằm theo trục nào?"},
    {"en": "Each line: what goes in, which axis, how far?", "vi": "Mỗi dòng: lấy gì vào, theo trục nào, đi bao xa?"},
]
