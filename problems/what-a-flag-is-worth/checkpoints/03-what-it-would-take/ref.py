def answer(p):
    right = p["rare"] * p["hit"]                        # in 10,000 uploads
    wrong = right * (100 - p["want"]) / p["want"]       # so that `right` is `want` percent of the two together
    return {"need": 1000 * wrong / (100 * (100 - p["rare"]))}
