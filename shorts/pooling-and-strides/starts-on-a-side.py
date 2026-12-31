'Locate a peak lost beyond the last full window.'
KIND = 'number'
SECONDS = 20
SEED = 'sliding-windows/starts-on-a-side'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 8


def make(rng):
    width = int(rng.integers(6, 23))
    side = int(rng.integers(2, 5))
    stride = int(rng.integers(1, side + 1))
    start = ((width - side) // stride) * stride
    return {"width": width, "side": side, "stride": stride,
            "answer": start, "last": start + side - 1, "next": start + stride}


def check(p):
    width, side, stride = (p[k] for k in ("width", "side", "stride"))
    assert max(x for x in range(0, width, stride) if x + side <= width) == p["answer"]


ASK = {
    'en': 'Max pool a {{ side }} × {{ width }} map with {{ side }} × {{ side }} windows, stride {{ stride }}, and no padding. What column does the last window start in? Count from 0.',
    'vi': 'Max pooling bản đồ {{ side }} × {{ width }} với cửa sổ {{ side }} × {{ side }}, bước trượt {{ stride }}, không đệm biên. Cửa sổ cuối bắt đầu ở cột nào? Đánh số từ 0.',
}
ANSWER = "answer"
SLIPS = [
    ('next', {'en': 'That start would leave a partial window.', 'vi': 'Bắt đầu ở đó thì cửa sổ bị thiếu.'}),
]
WHY = {
    'en': 'The last full window starts at {{ answer }} and ends at {{ last }}. The next start, {{ next }}, would put part of the window outside.',
    'vi': 'Cửa sổ cuối bắt đầu ở cột {{ answer }} và kết thúc ở cột {{ last }}. Bắt đầu ở cột {{ next }} thì cửa sổ sẽ lấn ra ngoài.',
}

HINTS = [
    {'en': 'Where would the right edge land?', 'vi': 'Mép phải cửa sổ sẽ nằm ở đâu?'},
]
