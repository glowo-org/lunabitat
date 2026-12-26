"""Takes the wrong flags as a percentage of the right ones, not of all flags: 20 for every 100, not for every 80."""


def answer(p):
    wrong = p["rare"] * p["hit"] * (100 - p["want"]) / 100
    return {"need": 1000 * wrong / (100 * (100 - p["rare"]))}
