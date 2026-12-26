"""Takes the share of flags that may be wrong for the share of real photos that may be flagged."""


def answer(p):
    return {"need": 10 * (100 - p["want"])}
