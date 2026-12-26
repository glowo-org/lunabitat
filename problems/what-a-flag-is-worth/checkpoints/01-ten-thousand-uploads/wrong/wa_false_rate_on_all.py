"""Takes the false flags from all 10,000 uploads, not from the real photos only."""


def answer(p):
    right, wrong = p["rare"] * p["hit"], 100 * p["mistaken"]
    return {"flags": right + wrong, "worth": right / (right + wrong)}
