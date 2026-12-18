"""The hue of a pure colour, halfway or a quarter between two corners of the wheel."""
KIND = "number"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 12


def make(rng):
    import colorsys

    while True:
        hue = int(rng.choice([15, 30, 45, 75, 90, 105, 135, 150, 165, 195, 210, 225, 255, 270, 285, 315, 330, 345]))
        rgb = [round(c, 2) for c in colorsys.hsv_to_rgb(hue / 360, 1, 1)]
        r, g, b = rgb
        raw, offset = ((g - b), 0) if r == 1 else ((b - r), 120) if g == 1 else ((r - g), 240)
        top = "RGB"[0 if r == 1 else 1 if g == 1 else 2]
        pair = {"R": "G - B", "G": "B - R", "B": "R - G"}[top]
        bare = round(60 * raw)
        if bare != hue:
            return {"rgb": rgb, "answer": hue, "bare": bare, "offset": offset, "top": top, "pair": pair, "wrap": top == "R"}


def check(p):
    r, g, b = p["rgb"]
    mx, d = max(p["rgb"]), max(p["rgb"]) - min(p["rgb"])
    h = 60 * (((g - b) / d) % 6) if mx == r else 60 * ((b - r) / d + 2) if mx == g else 60 * ((r - g) / d + 4)
    assert abs(h - p["answer"]) < 1e-9


ASK = {
    "en": "What is the hue, in degrees from 0 to 360, of $(R, G, B) = ({{ rgb | map('num') | join(', ') }})$?",
    "vi": "Sắc độ (hue), tính bằng độ từ 0 đến 360, của $(R, G, B) = ({{ rgb | map('num') | join(', ') }})$ là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("bare", {"en": "{% if wrap %}The angle is correct, but write it between 0 and 360: add 360.{% else %}That is the angle from {{ 'green' if top == 'G' else 'blue' }}. Add the {{ offset }} where {{ 'green' if top == 'G' else 'blue' }} sits.{% endif %}", "vi": "{% if wrap %}Đúng góc, nhưng phải viết trong khoảng 0 đến 360: cộng 360.{% else %}Đó là góc tính từ {{ 'xanh lục' if top == 'G' else 'xanh lam' }}. Cộng thêm {{ offset }}, chỗ của {{ 'xanh lục' if top == 'G' else 'xanh lam' }}.{% endif %}"})]
WHY = {
    "en": "{{ {'R': 'Red (0)', 'G': 'Green (120)', 'B': 'Blue (240)'}[top] }} is the largest, so start there. Here $\\max - \\min = 1$, so add $60\\,({{ pair }}) = {{ bare }}$ degrees{% if wrap %}, then 360 to leave the negative side{% endif %}: {{ answer }}.",
    "vi": "{{ {'R': 'Đỏ (0)', 'G': 'Xanh lục (120)', 'B': 'Xanh lam (240)'}[top] }} lớn nhất, nên bắt đầu từ đó. Ở đây $\\max - \\min = 1$, nên cộng $60\\,({{ pair }}) = {{ bare }}$ độ{% if wrap %}, rồi cộng 360 để ra khỏi phía âm{% endif %}: {{ answer }}.",
}
HINTS = [
    {"en": "Red sits at 0, green at 120 and blue at 240. Start from the largest channel. Which of its two neighbours pulls it away?", "vi": "Đỏ nằm ở 0, xanh lục ở 120, xanh lam ở 240. Bắt đầu từ kênh lớn nhất. Màu nào trong hai màu bên cạnh kéo nó lệch đi?"},
    {"en": "{{ {'R': 'Red', 'G': 'Green', 'B': 'Blue'}[top] }} is the largest, and $\\max - \\min = 1$. Add $60\\,({{ pair }})$ to its angle.{% if wrap %} If you end up below 0, add 360.{% endif %}", "vi": "{{ {'R': 'Đỏ', 'G': 'Xanh lục', 'B': 'Xanh lam'}[top] }} lớn nhất, và $\\max - \\min = 1$. Cộng $60\\,({{ pair }})$ vào góc của nó.{% if wrap %} Nếu ra số âm thì cộng 360.{% endif %}"},
]
