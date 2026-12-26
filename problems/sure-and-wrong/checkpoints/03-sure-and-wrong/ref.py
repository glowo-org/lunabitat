def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    n = p["sure"]  # the score is -ln n for a photo with a bird, ln n for one without
    q = 1 / (n + 1) if y else n / (n + 1)
    # the square's slope in q, times the sigmoid's; the logarithm leaves prediction minus target
    return {"sq": 2 * (q - y) * q * (1 - q), "lg": q - y}
