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
    k = p["k"]
    assert np.lib.stride_tricks.sliding_window_view(m, (k, k)).any(axis=(2, 3)).sum() == p["answer"]


ASK = {
    "en": "Two single pixels lie in one row, {% if gap %}with {{ gap }} empty pixel{{ 's' if gap > 1 }} between them{% else %}side by side{% endif %}. Dilate with a ${{ k }} \\times {{ k }}$ square. How many pixels are on?",
    "vi": "Hai điểm ảnh đơn lẻ nằm trên cùng một hàng, {% if gap %}cách nhau {{ gap }} điểm ảnh trống{% else %}sát cạnh nhau{% endif %}. Giãn (dilation) bằng hình vuông ${{ k }} \\times {{ k }}$. Có bao nhiêu điểm ảnh bật?",
}
ANSWER = "answer"
SLIPS = [("double", {"en": "{% if shared %}The two squares overlap: count the shared part once.{% else %}That is one square. There are two, and they do not touch each other's pixels.{% endif %}", "vi": "{% if shared %}Hai hình vuông chồng lên nhau: phần chung chỉ đếm một lần.{% else %}Đó là một hình vuông. Có hai hình, và chúng không chung điểm ảnh nào.{% endif %}"})]
WHY = {
    "en": "Each pixel grows into a ${{ k }} \\times {{ k }}$ square. {% if shared %}Together they are ${{ width }}$ wide and ${{ k }}$ high: {{ answer }}.{% else %}They are too far apart to overlap: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
    "vi": "Mỗi điểm nở thành một hình vuông ${{ k }} \\times {{ k }}$. {% if shared %}Gộp lại chúng rộng ${{ width }}$ và cao ${{ k }}$: {{ answer }}.{% else %}Chúng cách xa nhau nên không chồng: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
}
