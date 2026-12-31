'Compare valid pooling with pooling after adding real zero cells.'
KIND = 'number'
SECONDS = 20
SEED = 'pooling/negative-window'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    left, right, edge = rng.choice(range(-12, -1), size=3, replace=False).tolist()
    fill = int(rng.choice([0, -1, -13]))
    return {"left": left, "right": right, "edge": edge, "fill": fill,
            "answer": max(edge, fill), "ignore": min(edge, fill)}


def check(p):
    import numpy as np

    a = np.tile([p["left"], p["right"], p["edge"], p["fill"]], (2, 1))
    assert np.lib.stride_tricks.sliding_window_view(a, (2, 2))[0, 2].max() == p["answer"]


ASK = {
    'en': 'Both rows of a map are $[{{ left }}, {{ right }}, {{ edge }}]$. Add a column of {{ fill }} on the right. With 2 × 2 max pooling and stride 2, what is the new rightmost output?',
    'vi': 'Hai hàng đều là $[{{ left }}, {{ right }}, {{ edge }}]$. Thêm một cột toàn {{ fill }} ở bên phải. Dùng max pooling 2 × 2 với bước trượt 2. Ô ngoài cùng bên phải của đầu ra bằng bao nhiêu?',
}
ANSWER = "answer"
SLIPS = [
    ('ignore', {'en': 'That is the smaller value in the right window.', 'vi': 'Đó là giá trị nhỏ hơn trong cửa sổ bên phải.'}),
]
WHY = {
    'en': 'The right window contains {{ edge }} and {{ fill }}. Its maximum is {{ answer }}.',
    'vi': 'Cửa sổ bên phải chứa {{ edge }} và {{ fill }}. Giá trị lớn nhất là {{ answer }}.',
}

HINTS = [
    {'en': 'Which two columns form the right window?', 'vi': 'Hai cột nào nằm trong cửa sổ bên phải?'},
]
