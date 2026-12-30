"""Whether a line survives a median filter."""
KIND = "choice"
SECONDS = 20
SEED = "rank-filter/thin-line"
COMPOSER = "GPT-6.2 Sol"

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
    "en": "Far from its ends, a vertical white strip is {{ t }} pixel{{ 's' if t > 1 }} wide on black. What happens to its width under a ${{ k }} \\times {{ k }}$ median filter? Ignore image borders.",
    "vi": "Xa hai đầu, một dải trắng dọc rộng {{ t }} điểm ảnh trên nền đen. Chiều rộng của dải thay đổi thế nào khi dùng bộ lọc trung vị ${{ k }} \\times {{ k }}$? Bỏ qua biên ảnh.",
}
STAYS, GOES = {"en": "it stays as it is", "vi": "nó giữ nguyên"}, {"en": "it disappears", "vi": "nó biến mất"}
RIGHT = {lang: "{% if stays %}" + STAYS[lang] + "{% else %}" + GOES[lang] + "{% endif %}" for lang in STAYS}
WRONG = [
    ({lang: "{% if stays %}" + GOES[lang] + "{% else %}" + STAYS[lang] + "{% endif %}" for lang in STAYS},
     {"en": "Count the white columns in a window centred on the line: {{ t }} of {{ k }}. That is {{ 'more' if stays else 'less' }} than half.", "vi": "Đếm số cột trắng trong cửa sổ đặt giữa đường: {{ t }} trên {{ k }}. Như vậy là {{ 'hơn' if stays else 'chưa tới' }} một nửa."}),
    ({"en": "it turns gray and wider", "vi": "nó xám đi và rộng ra"}, {"en": "That is what a mean filter does. A median returns a value that is in the window.", "vi": "Đó là việc của bộ lọc trung bình. Trung vị trả về một giá trị có sẵn trong cửa sổ."}),
    ({"en": "it gets thinner", "vi": "nó mảnh đi"}, {"en": "Away from the ends of this vertical strip, either all its white columns have a white majority or none do.", "vi": "Xa hai đầu dải dọc, hoặc cửa sổ ở mọi cột trắng đều có đa số điểm trắng, hoặc không cột nào có."}),
]
WHY = {
    "en": "The median picks the majority. White wins when the line is thicker than half the window: {{ t }} against {{ k }} / 2.",
    "vi": "Trung vị chọn bên đa số. Trắng thắng khi đường dày hơn nửa cửa sổ: {{ t }} so với {{ k }} / 2.",
}

HINTS = [
    {"en": "White columns inside one filter window.", "vi": "Các cột trắng nằm trong một cửa sổ lọc."},
    {"en": "A window centred at the strip's edge.", "vi": "Cửa sổ đặt tâm ở rìa dải trắng."},
]
