"""Reads the table the wrong way round: the row of an animal where the column of its label is asked."""


def answer(p):
    shares, table = p["photos"]["shares"], p["photos"]["table"]
    fox = [s * v for s, v in zip(shares, table[2])]                        # what the photos of foxes are labelled
    wrong = sum(shares[k] * (sum(row[k] for row in table) - table[k][k]) for k in range(3))
    return {"labelled": sum(fox) / 10000, "trust": fox[2] / sum(fox), "mislabelled": wrong / 10000}
