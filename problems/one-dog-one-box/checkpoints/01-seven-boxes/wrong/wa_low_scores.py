"""A score below 1/2 is taken for a false alarm."""


def answer(p):
    return {"alarms": [k for k, s in enumerate(p["scores"], 1) if s < 50]}
