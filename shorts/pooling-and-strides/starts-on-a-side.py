"""Count only full windows along one side."""
KIND = "number"
SECONDS = 15
SEED = "sliding-windows/starts-on-a-side"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    s, k = int(rng.integers(2, 5)), int(rng.integers(2, 5))
    steps = int(rng.integers(1, 5))
    n = k + s * steps + int(rng.integers(1, s))
    return {"n": n, "k": k, "s": s, "last": steps * s, "end": steps * s + k - 1,
            "next": (steps + 1) * s, "jumps": steps, "answer": (n - k) // s + 1,
            "rounded_up": (n - k + s - 1) // s + 1}


def check(p):
    starts = [i for i in range(0, p["n"], p["s"]) if len(list(range(p["n"]))[i:i + p["k"]]) == p["k"]]
    assert len(starts) == p["answer"] and starts[-1] == p["last"]


ASK = {
    "en": "Slide along {{ n }} columns with a window {{ k }} columns wide. Start at column 0, jump {{ s }} columns each time and keep only full windows. How many fit?",
    "vi": "Trượt cửa sổ rộng {{ k }} cột qua {{ n }} cột. Bắt đầu ở cột 0, mỗi lần tiến {{ s }} cột và chỉ lấy cửa sổ nằm trọn bên trong. Có bao nhiêu cửa sổ?",
}
ANSWER = "answer"
SLIPS = [
    ("rounded_up", {"en": "That counts the start at {{ next }} too, but the window there runs past the edge.", "vi": "Cách này đếm cả vị trí bắt đầu ở cột {{ next }}, nơi cửa sổ vượt ra ngoài mép."}),
    ("jumps", {"en": "That counts the jumps. The window at column 0 comes before the first jump.", "vi": "Đó là số lần tiến. Trước lần tiến đầu tiên đã có cửa sổ ở cột 0."}),
]
WHY = {
    "en": "Start at 0 and step by {{ s }} through column {{ last }}, where the window ends at column {{ end }}. That gives {{ answer }} full windows.",
    "vi": "Bắt đầu ở 0, bước {{ s }} cột đến cột {{ last }}, nơi cửa sổ kết thúc ở cột {{ end }}. Có {{ answer }} cửa sổ nằm trọn bên trong.",
}
HINTS = [
    {"en": "Picture the columns where windows start.", "vi": "Hình dung các cột mà cửa sổ bắt đầu."},
    {"en": "Does the last window stay inside?", "vi": "Cửa sổ cuối có còn nằm trọn bên trong không?"},
]
