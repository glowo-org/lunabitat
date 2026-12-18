"""The area of two dilated pixels that may overlap."""
KIND = "number"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    r = int(rng.choice([1, 2]))
    k = 2 * r + 1
    d = int(rng.integers(1, k + 2))
    shared = max(0, k - d) * k
    return {"k": k, "d": d, "gap": d - 1, "shared": shared, "answer": 2 * k * k - shared, "double": 2 * k * k if shared else k * k, "width": k + d if shared else 0}


def check(p):
    import numpy as np

    m = np.zeros((15, 25), bool)
    m[7, 8] = m[7, 8 + p["d"]] = True
    assert np.lib.stride_tricks.sliding_window_view(m, (p["k"], p["k"])).any(axis=(2, 3)).sum() == p["answer"]


ASK = {
    "en": "Near the middle of a large black image, two white pixels lie in one row, {% if gap %}with {{ gap }} black pixel{{ 's' if gap > 1 }} between them{% else %}side by side{% endif %}. You apply a **dilation** with a ${{ k }} \\times {{ k }}$ square. How many pixels are white afterwards?",
    "vi": "Gần giữa một ảnh đen lớn có hai điểm ảnh trắng trên cùng một hàng, {% if gap %}cách nhau {{ gap }} điểm ảnh đen{% else %}sát cạnh nhau{% endif %}. Bạn dùng **phép giãn (dilation)** với hình vuông ${{ k }} \\times {{ k }}$. Sau đó có bao nhiêu điểm ảnh trắng?",
}
ANSWER = "answer"
SLIPS = [("double", {"en": "{% if shared %}The two squares overlap: count the shared part once.{% else %}That is one square. There are two, and they do not overlap.{% endif %}", "vi": "{% if shared %}Hai hình vuông chồng lên nhau: phần chung chỉ đếm một lần.{% else %}Đó là một hình vuông. Có hai hình, và chúng không chồng lên nhau.{% endif %}"})]
WHY = {
    "en": "Each pixel grows into a ${{ k }} \\times {{ k }}$ square. {% if shared %}Together they are {{ width }} wide and {{ k }} high: {{ answer }}.{% else %}They do not overlap: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
    "vi": "Mỗi điểm ảnh nở thành một hình vuông ${{ k }} \\times {{ k }}$. {% if shared %}Gộp lại chúng rộng {{ width }} và cao {{ k }}: {{ answer }}.{% else %}Chúng không chồng lên nhau: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
}
HINTS = [
    {"en": "What does a single white pixel turn into under this dilation?", "vi": "Dưới phép giãn này, một điểm trắng đơn lẻ biến thành hình gì?"},
    {"en": "Each one becomes a ${{ k }} \\times {{ k }}$ square around itself, and the two centres are {{ d }} column{{ 's' if d > 1 }} apart. Do the squares overlap?", "vi": "Mỗi điểm thành một hình vuông ${{ k }} \\times {{ k }}$ quanh nó, và hai tâm cách nhau {{ d }} cột. Hai hình vuông có chồng lên nhau không?"},
]
