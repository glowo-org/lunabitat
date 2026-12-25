"""Sort three single-channel pixels by how bright they turn in grayscale."""
KIND = "order"
SECONDS = 25
SEED = "luma/pure-colour-order"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    weights = [3, 6, 1]
    while True:
        levels = rng.choice([20, 40, 60, 80, 100, 140, 180, 220], size=3).tolist()
        grey = [w * level // 10 for w, level in zip(weights, levels)]
        if len(set(grey)) == 3:
            break
    ranked = sorted(range(3), key=grey.__getitem__)
    pixels = [[level if i == j else 0 for j in range(3)] for i, level in enumerate(levels)]
    steps = [f"{'ABC'[i]} $({', '.join(map(str, pixels[i]))})$" for i in ranked]
    return {"pixels": pixels, "ranked": ranked, "steps": steps, "grey": grey}


def check(p):
    from fractions import Fraction

    values = [sum(w * c for w, c in zip(map(Fraction, ("0.3", "0.6", "0.1")), rgb))
              for rgb in p["pixels"]]
    assert values == p["grey"]
    assert all(values[a] < values[b]
               for a, b in zip(p["ranked"], p["ranked"][1:]))
    assert sorted(p["ranked"]) == [0, 1, 2]


ASK = {
    "en": "Use $Y = 0.3R + 0.6G + 0.1B$. Put these RGB pixels in order from darkest to lightest in grayscale.",
    "vi": "Dùng $Y = 0.3R + 0.6G + 0.1B$. Xếp các điểm ảnh RGB theo mức xám từ tối nhất đến sáng nhất.",
}
STEPS = ["{{ steps[0] }}", "{{ steps[1] }}", "{{ steps[2] }}"]
WHY = {
    "en": "A keeps 0.3 of its red for {{ grey[0] }}, B keeps 0.6 of its green for {{ grey[1] }}, and C keeps 0.1 of its blue for {{ grey[2] }}.",
    "vi": "A lấy 0.3 lần kênh đỏ, ra {{ grey[0] }}. B lấy 0.6 lần kênh xanh lá, ra {{ grey[1] }}. C lấy 0.1 lần kênh xanh dương, ra {{ grey[2] }}.",
}
HINTS = [
    {"en": "Same level in red, green, blue: equally bright?", "vi": "Cùng một mức ở đỏ, xanh lá, xanh dương: có sáng như nhau không?"},
]
