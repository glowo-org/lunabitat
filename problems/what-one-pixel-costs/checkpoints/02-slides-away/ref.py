def answer(p):
    u, v, t = p["u"], p["v"], p["t"]
    a, b = p["w"] - u * t, p["h"] - v * t  # the sides of the shared part
    return {"strips": [u * b, v * a], "dI": -(u * b + v * a)}
