"""Otsu's score from a split's class sizes and means."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"


def make(rng):
    total = int(rng.choice([4, 8, 12]))
    low = (total // 4) * int(rng.integers(1, 4))
    mean_low = int(rng.choice([2, 4, 6, 8]))
    gap = int(rng.choice([2, 4, 8]))
    weight_product = (low / total) * ((total - low) / total)
    return {"total": total, "low": low, "mean_low": mean_low, "mean_high": mean_low + gap,
            "gap": gap, "weight_product": weight_product,
            "score": weight_product * gap ** 2, "no_square": weight_product * gap, "no_weights": gap ** 2}


def check(p):
    import numpy as np

    # The variance of the assigned class means over all pixels.
    assigned_means = np.repeat([p["mean_low"], p["mean_high"]], [p["low"], p["total"] - p["low"]])
    assert np.isclose(assigned_means.var(), p["score"])
    assert p["score"] not in (p["no_square"], p["no_weights"])


ASK = {
    "en": "A threshold puts {{ low }} of {{ total }} pixels in class 0. The class means are {{ mean_low }} and {{ mean_high }}. What is the between-class variance?",
    "vi": "Một ngưỡng đưa {{ low }} trong số {{ total }} điểm ảnh vào lớp 0. Trung bình của hai lớp là {{ mean_low }} và {{ mean_high }}. Phương sai giữa hai lớp là bao nhiêu?",
}
ANSWER = "score"
SLIPS = [
    ("no_square", {"en": "Square the gap between the means before weighting it.", "vi": "Bình phương độ chênh giữa hai trung bình trước khi nhân trọng số."}),
    ("no_weights", {"en": "The squared gap is weighted by the product of the two class fractions.", "vi": "Bình phương độ chênh còn phải nhân với tích tỉ lệ của hai lớp."}),
]
WHY = {
    "en": "Multiply the two class fractions and the squared gap between the means: $\\tfrac{ {{ low }} }{ {{ total }} } \\cdot \\tfrac{ {{ total - low }} }{ {{ total }} } \\cdot {{ gap }}^2 = {{ score | num }}$.",
    "vi": "Nhân tỉ lệ của hai lớp với bình phương độ chênh giữa hai trung bình: $\\tfrac{ {{ low }} }{ {{ total }} } \\cdot \\tfrac{ {{ total - low }} }{ {{ total }} } \\cdot {{ gap }}^2 = {{ score | num }}$.",
}
HINTS = [
    {"en": "Three things are multiplied: the fraction of pixels in each of the two classes, and the gap between the means. One of them is squared.", "vi": "Có ba thứ nhân với nhau: tỉ lệ điểm ảnh của từng lớp trong hai lớp, và độ chênh giữa hai trung bình. Một trong ba được bình phương."},
    {"en": "Class 0 has $\\tfrac{ {{ low }} }{ {{ total }} }$ of the pixels, the other class has the rest. Square the gap ${{ mean_high }} - {{ mean_low }}$ and multiply all three.", "vi": "Lớp 0 có $\\tfrac{ {{ low }} }{ {{ total }} }$ số điểm ảnh, lớp kia có phần còn lại. Bình phương độ chênh ${{ mean_high }} - {{ mean_low }}$ rồi nhân cả ba."},
]
