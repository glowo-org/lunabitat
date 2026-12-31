"""Tell when prefiltering keeps two small rows distinguishable."""
KIND = "choice"
SECONDS = 24
SEED = "image-pyramid/stripes-without-a-blur"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    a = int(rng.integers(0, 10))
    step = int(rng.integers(1, 5))
    b = a + 2 * step
    midpoint = a + step
    solid = int(rng.choice([a, midpoint, b]))
    first_helps = solid != midpoint
    raw_helps = solid != a
    winner = 0 if first_helps and not raw_helps else 1 if raw_helps and not first_helps else 2
    return {"a": a, "b": b, "mid": midpoint, "solid": solid,
            "winner": winner, "wrong": [i for i in range(3) if i != winner]}


def check(p):
    import numpy as np

    stripes = np.tile([p["a"], p["b"]], 8)
    flat = np.full(stripes.shape, p["solid"])
    weights = np.array([1, 2, 1]) / 4

    def first(row):
        return np.convolve(row, weights, mode="same")[::2][1:-1]

    different = not np.array_equal(first(stripes), first(flat))
    different_raw = not np.array_equal(stripes[::2], flat[::2])
    assert [different and not different_raw, different_raw and not different,
            different and different_raw] == [i == p["winner"] for i in range(3)]


ASK = {
    "en": "A row alternates {{ a }} and {{ b }}, starting at {{ a }}. Another is all {{ solid }}. Keep even indices (from 0), with or without a centred (1, 2, 1)/4 pre-blur. Which methods leave different interiors?",
    "vi": "Một hàng xen kẽ {{ a }} và {{ b }}, bắt đầu bằng {{ a }}. Hàng kia toàn {{ solid }}. Thu nhỏ bằng cách giữ chỉ số chẵn (từ 0), có hoặc không làm mờ trước bằng bộ lọc tâm giữa (1, 2, 1)/4. Cách nào cho hai hàng ra khác nhau ở phần xa biên?",
}
OPTIONS = {
    "en": "{% set methods = ['only with a blur', 'only without a blur', 'both methods'] %}",
    "vi": "{% set methods = ['chỉ khi làm mờ trước', 'chỉ khi không làm mờ', 'cả hai cách'] %}",
}
RIGHT = {lang: text + "{{ methods[winner] }}" for lang, text in OPTIONS.items()}
WRONG = [
    ({lang: text + "{{ methods[wrong[%d]] }}" % i for lang, text in OPTIONS.items()},
     {"en": "The striped row gives {{ mid }} with a blur and {{ a }} without one. Compare both with the solid row’s {{ solid }}.",
      "vi": "Hàng sọc cho {{ mid }} nếu làm mờ trước và {{ a }} nếu bỏ qua bước đó. So cả hai với {{ solid }} của hàng đồng nhất."})
    for i in range(2)
]
WHY = {
    "en": "Away from the ends, the solid row stays at {{ solid }}. Without a blur the striped row becomes {{ a }}, and with a blur it becomes {{ mid }}. Once two rows coincide, a later blur cannot tell them apart.",
    "vi": "Xa hai đầu, hàng đồng nhất vẫn bằng {{ solid }}. Hàng sọc thành {{ a }} nếu bỏ qua làm mờ, và thành {{ mid }} nếu làm mờ trước. Nếu hai hàng đã giống nhau thì làm mờ sau đó cũng không phân biệt được chúng.",
}
HINTS = [
    {"en": "Track the striped row in both methods.", "vi": "Theo dõi hàng sọc qua cả hai cách."},
]
