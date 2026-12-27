"""Every line is marked."""


def answer(p):
    return {"alarms": list(range(1, len(p["boxes"]) + 1))}
