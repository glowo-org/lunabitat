'Recover the luma order of three equal-strength pure colours.'
KIND = 'order'
SECONDS = 15
SEED = 'luma/pure-colour-order'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    channels = rng.permutation(list("RGB")).tolist()
    level = int(rng.choice([50, 100, 150, 200, 250]))
    weights = {"R": 299, "G": 587, "B": 114}
    labels = sorted(zip(channels, "ABC"), key=lambda pair: weights[pair[0]], reverse=True)
    spots = [label for _, label in labels]
    return {"channels": channels, "level": level, "spots": spots}


def check(p):
    import numpy as np

    rgb = np.eye(3, dtype=int)[["RGB".index(c) for c in p["channels"]]] * p["level"]
    grey = (rgb @ [299, 587, 114] + 500) // 1000
    assert len(set(grey)) == 3
    assert ["ABC"[i] for i in np.argsort(-grey)] == p["spots"]


ASK = {
    'en': 'Spots A, B and C have only {{ channels | join(", ") }} nonzero, respectively. That channel is {{ level }} in each. Put the spots in order from highest to lowest BT.601 luma.',
    'vi': 'Ở A, B và C, kênh duy nhất khác 0 lần lượt là {{ channels | join(", ") }} và đều bằng {{ level }}. Xếp ba điểm từ mức xám BT.601 cao nhất đến thấp nhất.',
}
STEPS = ["{{ spots[0] }}", "{{ spots[1] }}", "{{ spots[2] }}"]
WHY = {
    'en': 'With equal active values, green gives the most luma, red is in the middle, and blue gives the least.',
    'vi': 'Khi ba kênh đang xét có giá trị bằng nhau, xanh lá cho mức xám cao nhất, rồi đến đỏ, rồi xanh dương.',
}

HINTS = [
    {'en': 'Which weight matters at each spot?', 'vi': 'Mỗi điểm dùng trọng số của kênh nào?'},
]
