def answer(p):
    a, b = p["better"], p["worse"]
    good = a / (a + b)                                  # both were equally likely before the pull
    return {"good": good, "again": good * a + (1 - good) * b}
