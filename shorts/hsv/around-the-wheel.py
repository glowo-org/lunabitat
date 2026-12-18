"""Colours in the order of their hue."""
KIND = "order"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8
WHEEL = [("orange", "cam", 30), ("yellow", "vàng", 60), ("green", "xanh lục", 120), ("cyan", "xanh lơ (cyan)", 180), ("blue", "xanh lam", 240), ("magenta", "hồng tím (magenta)", 300)]


def make(rng):
    picks = sorted(int(i) for i in rng.choice(6, 4, replace=False))
    return {"en": [WHEEL[i][0] for i in picks], "vi": [WHEEL[i][1] for i in picks], "deg": [WHEEL[i][2] for i in picks]}


def check(p):
    import colorsys

    rgb = {"orange": (1, 0.5, 0), "yellow": (1, 1, 0), "green": (0, 1, 0), "cyan": (0, 1, 1), "blue": (0, 0, 1), "magenta": (1, 0, 1)}
    hues = [round(360 * colorsys.rgb_to_hsv(*rgb[n])[0]) for n in p["en"]]
    assert hues == p["deg"] and hues == sorted(hues)


ASK = {
    "en": "Start at red, hue 0, and let the hue grow. In which order do these colours come?",
    "vi": "Bắt đầu từ đỏ, sắc độ (hue) 0, rồi cho sắc độ tăng dần. Các màu này xuất hiện theo thứ tự nào?",
}
STEPS = [{"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k} for k in range(4)]
WHY = {
    "en": "Red 0, green 120, blue 240, and between each two the mix of both: yellow 60, cyan 180, magenta 300. Here: ${{ deg | join(', ') }}$.",
    "vi": "Đỏ 0, xanh lục 120, xanh lam 240, và giữa mỗi hai màu là màu pha của chúng: vàng 60, xanh lơ 180, hồng tím 300. Ở đây: ${{ deg | join(', ') }}$.",
}
HINTS = [
    {"en": "Red, green and blue come in that order, a third of the circle apart. The other colours are mixes: which two does each one mix?", "vi": "Đỏ, xanh lục, xanh lam nằm theo thứ tự đó, cách nhau một phần ba vòng. Các màu khác là màu pha: mỗi màu pha từ hai màu nào?"},
    {"en": "Yellow mixes red and green, cyan mixes green and blue, magenta mixes blue and red.{% if 'orange' in en %} Orange lies between red and yellow.{% endif %} Each mix lies between its two colours.", "vi": "Vàng là đỏ pha xanh lục, xanh lơ là xanh lục pha xanh lam, hồng tím là xanh lam pha đỏ.{% if 'orange' in en %} Cam nằm giữa đỏ và vàng.{% endif %} Màu pha nằm giữa hai màu của nó."},
]
