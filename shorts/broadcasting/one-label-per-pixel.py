"""Repair a nearest-centre lookup after broadcasting the pairs."""
KIND = "choice"
SECONDS = 26
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    n, k = rng.integers(2, 5, size=2).tolist()
    delta = str(rng.choice(["x[:, None] - c", "x - c[:, None]"]))
    axis = 1 if delta.startswith("x[") else 0
    pixels = list(range(n))
    centres = [8 * ((j + n + axis) % k) for j in range(k)]
    code = f"d = (({delta}) ** 2).sum(-1)\nlabel = d.argmin()"
    return {"code": code, "pixels": pixels, "centres": centres, "axis": axis, "n": n, "k": k,
            "other": 1 - axis, "best": centres.index(0)}


def check(p):
    import numpy as np

    x = np.array([[r, 0, 0] for r in p["pixels"]])
    c = np.array([[r, 0, 0] for r in p["centres"]])
    want = [min(range(len(c)), key=lambda j: sum((pixel - c[j]) ** 2)) for pixel in x]

    def run(expr):
        scope = {"x": x, "c": c}
        exec(p["code"].replace("d.argmin()", expr), scope)
        return scope["label"]

    assert want == [p["best"]] * len(x)
    assert not np.array_equal(run("d.argmin()"), want)
    assert np.array_equal(run(f"d.argmin({p['axis']})"), want)
    assert not np.array_equal(run(f"d.argmin({p['other']})"), want)
    assert not np.array_equal(run(f"d.min({p['axis']})"), want)


ASK = {
    "en": "RGB rows: `x` has {{ n }} pixels, `c` has {{ k }} centres. `label` gives one number. To get the nearest centre index per pixel, replace `d.argmin()` with what?\n\n```python\n{{ code }}\n```",
    "vi": "Mỗi hàng là một bộ RGB. `x` có {{ n }} điểm ảnh, `c` có {{ k }} tâm. `label` chỉ cho một số. Muốn lấy chỉ số tâm gần nhất của từng điểm ảnh thì thay `d.argmin()` bằng gì?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`d.argmin({{ axis }})`"
WRONG = [
    ("`d.argmin({{ other }})`", {"en": "That finds the nearest pixel for each centre.",
                                "vi": "Cách đó tìm điểm ảnh gần nhất cho từng tâm."}),
    ("`d.min({{ axis }})`", {"en": "That returns distances instead of centre indices.",
                             "vi": "Kết quả là khoảng cách, không phải chỉ số tâm."}),
]
WHY = {
    "en": "The {{ k }} centres run along axis {{ axis }} of `d`. Take the index of the smallest distance along that axis to get {{ n }} labels.",
    "vi": "{{ k }} tâm nằm dọc theo trục {{ axis }} của `d`. Lấy chỉ số của khoảng cách nhỏ nhất theo trục đó để được {{ n }} nhãn.",
}
HINTS = [
    {"en": "Which axis of `d` runs over the centres?", "vi": "Trục nào của `d` chạy theo các tâm?"},
    {"en": "`argmin(axis)`: which axis is gone afterwards?", "vi": "`argmin(axis)`: sau đó trục nào biến mất?"},
]
