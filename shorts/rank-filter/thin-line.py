"""Whether a line survives a median filter."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    k = int(rng.choice([3, 5, 7, 9]))
    t = int(rng.integers(1, k))
    return {"k": k, "t": t, "half": k // 2, "stays": 2 * t > k}


def check(p):
    import numpy as np

    k, t = p["k"], p["t"]
    m = np.zeros((31, 31))
    m[:, 12:12 + t] = 1
    out = np.median(np.lib.stride_tricks.sliding_window_view(m, (k, k)), axis=(2, 3))[10]
    wide = int(out.sum())
    assert set(out) <= {0.0, 1.0} and wide == (t if p["stays"] else 0)


ASK = {
    "en": "A long straight white line, {{ t }} pixel{{ 's' if t > 1 }} thick, on black. What does a ${{ k }} \\times {{ k }}$ median filter do to it?",
    "vi": "Một đường thẳng trắng dài, dày {{ t }} điểm ảnh, trên nền đen. Bộ lọc trung vị ${{ k }} \\times {{ k }}$ làm gì với nó?",
}
STAYS, GOES = {"en": "it stays as it is", "vi": "nó giữ nguyên"}, {"en": "it disappears", "vi": "nó biến mất"}
RIGHT = {lang: "{% if stays %}" + STAYS[lang] + "{% else %}" + GOES[lang] + "{% endif %}" for lang in STAYS}
WRONG = [
    ({lang: "{% if stays %}" + GOES[lang] + "{% else %}" + STAYS[lang] + "{% endif %}" for lang in STAYS},
     {"en": "Count the white columns in a window centred on the line: {{ t }} of {{ k }}. That is {{ 'more' if stays else 'less' }} than half.", "vi": "Đếm số cột trắng trong cửa sổ đặt giữa đường: {{ t }} trên {{ k }}. Như vậy là {{ 'hơn' if stays else 'chưa tới' }} một nửa."}),
    ({"en": "it turns gray and wider", "vi": "nó xám đi và rộng ra"}, {"en": "That is what a mean filter does. A median returns a value that is in the window.", "vi": "Đó là việc của bộ lọc trung bình. Trung vị trả về một giá trị có sẵn trong cửa sổ."}),
    ({"en": "it gets thinner", "vi": "nó mảnh đi"}, {"en": "A straight line stays whole or goes completely.", "vi": "Một đường thẳng hoặc còn nguyên, hoặc mất hẳn."}),
]
WHY = {
    "en": "The median picks the majority. White wins when the line is thicker than half the window: {{ t }} against {{ k }} / 2.",
    "vi": "Trung vị chọn bên đa số. Trắng thắng khi đường dày hơn nửa cửa sổ: {{ t }} so với {{ k }} / 2.",
}
HINTS = [
    {"en": "With only black and white, the median is the majority.", "vi": "Khi chỉ có đen và trắng, trung vị là bên chiếm đa số."},
    {"en": "Centre the window on the line: {{ t }} of its {{ k }} columns are white.", "vi": "Đặt cửa sổ ngay giữa đường: {{ t }} trong {{ k }} cột của nó là trắng."},
]
