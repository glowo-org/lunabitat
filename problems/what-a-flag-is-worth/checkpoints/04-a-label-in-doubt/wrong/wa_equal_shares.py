"""Reads the table alone, down the column, as if the three animals were equally common."""


def _numbers(p):
    shares, table = p["photos"]["shares"], p["photos"]["table"]
    fox = [s * row[2] for s, row in zip(shares, table)]
    right = sum(s * row[k] for k, (s, row) in enumerate(zip(shares, table)))
    return shares, table, fox, {"labelled": sum(fox) / 10000, "trust": fox[2] / sum(fox), "mislabelled": (10000 - right) / 10000}


def answer(p):
    shares, table, fox, good = _numbers(p)
    return {"labelled": sum(row[2] for row in table) / 300, "trust": table[2][2] / sum(row[2] for row in table),
            "mislabelled": sum(100 - table[k][k] for k in range(3)) / 300}
