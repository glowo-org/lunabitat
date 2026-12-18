"""An object pixel no brighter than the background prevents a perfect global threshold."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    top = int(rng.integers(12, 230))
    background = [top - 4, top]
    dark = top - int(rng.integers(0, 4))  # as bright as the brightest background pixel, or darker
    candidates = [[dark, top + 6], [top + 1, top + 4], [top + 2, top + 9]]
    impossible, possible = [], []
    for pair in candidates:
        (impossible if min(pair) <= max(background) else possible).append(pair)
    return {"background": background, "right": impossible[0], "wrong": possible, "dark": dark, "top": top}


def check(p):
    import numpy as np

    pairs = [p["right"], *p["wrong"]]
    for pair, expected in zip(pairs, [False, True, True]):
        pixels = np.array([*p["background"], *pair])
        truth = [False, False, True, True]
        assert any((pixels > t).tolist() == truth for t in range(256)) == expected


ASK = {
    "en": "The background has only the values {{ background | join(' and ') }}. Object pixels must be above the threshold, background pixels must not. For which object values does no threshold work?",
    "vi": "Nền chỉ có hai mức xám {{ background | join(' và ') }}. Điểm ảnh của vật phải lớn hơn ngưỡng, điểm ảnh nền thì không. Với cặp giá trị nào của vật thì không ngưỡng nào tách đúng?",
}
RIGHT = "{{ right | join(', ') }}"
WRONG = [
    ("{{ wrong[0] | join(', ') }}",
     {"en": "A gap of one gray level is enough when the brightest background value can be the threshold.",
      "vi": "Chênh một mức xám là đủ vì có thể chọn giá trị nền sáng nhất làm ngưỡng."}),
    ("{{ wrong[1] | join(', ') }}",
     {"en": "A range of object values is fine when even the darkest object pixel is brighter than the background.",
      "vi": "Vật có thể có nhiều mức xám, miễn là điểm ảnh tối nhất của vật vẫn sáng hơn mọi điểm ảnh nền."}),
]
WHY = {
    "en": "The threshold must be at least {{ top }} to keep all the background in class 0. Then the object pixels of value {{ dark }} land in class 0 too.",
    "vi": "Ngưỡng phải từ {{ top }} trở lên thì cả nền mới nằm trong lớp 0. Khi đó các điểm ảnh của vật có giá trị {{ dark }} cũng rơi vào lớp 0.",
}
HINTS = [
    {"en": "First think of the background only. What is the lowest threshold that keeps all of it in the lower class?", "vi": "Trước hết chỉ xét nền. Ngưỡng thấp nhất giữ được cả nền ở lớp dưới là bao nhiêu?"},
    {"en": "The threshold has to be {{ top }} or more. Now every object value must be above it, also the darkest one.", "vi": "Ngưỡng phải từ {{ top }} trở lên. Giờ mọi giá trị của vật phải lớn hơn ngưỡng, kể cả giá trị tối nhất."},
]
