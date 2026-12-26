def answer(p):
    # sideways the IoU is 100 (w - x) / (w + x), with the slope -200 / w at x = 0
    return {"w1": 200 * p["c"][1] / p["c"][0]}
