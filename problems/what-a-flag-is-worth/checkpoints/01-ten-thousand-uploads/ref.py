def answer(p):
    r, h, a = p["rare"], p["hit"], p["mistaken"]          # percents, so a product counts pictures in 10,000 uploads
    right, wrong = r * h, (100 - r) * a
    return {"flags": right + wrong, "worth": right / (right + wrong)}
