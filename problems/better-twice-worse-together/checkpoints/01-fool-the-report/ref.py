"""Many tables are right, so the typed one is judged by the rules of the page, in whole numbers. One that is no test at
all is refused, and one that does not do what is asked is told the first of the three sentences that is not true."""
from answers import Missed, Refused, whole

NAMES = ("A, printed", "A, handwritten", "B, printed", "B, handwritten")
MINE = [[18, 20], [90, 180], [144, 180], [8, 20]]       # A printed, A handwritten, B printed, B handwritten: right, seen


def counts(T) -> list:
    """The table in whole numbers, or why it is no test."""
    table = [[whole(v) for v in line] for line in T]
    for name, (right, seen) in zip(NAMES, table):
        if any(v is None or v < 0 for v in (right, seen)):
            raise Refused(f"{name}: a count is a whole number, 0 or more")
        if not 20 <= seen <= 200:
            raise Refused(f"{name}: the number of pages seen must be from 20 to 200")
        if right > seen:
            raise Refused(f"{name}: more pages right than seen")
    return table


def missed(table) -> str | None:
    """The first of the three sentences that is not true, or None: shares compared as products, so nothing is rounded."""
    (a1, n1), (a2, n2), (b1, m1), (b2, m2) = table
    if a1 * m1 <= b1 * n1:
        return "On printed pages, the share of A is not larger than the share of B."
    if a2 * m2 <= b2 * n2:
        return "On handwritten pages, the share of A is not larger than the share of B."
    if (b1 + b2) * (n1 + n2) <= (a1 + a2) * (m1 + m2):
        return "The overall share of B is not larger than the overall share of A."
    return None


def answer(p, got=None):
    if got is None:
        return {"T": MINE}
    if why := missed(counts(got["T"])):
        raise Missed(why)
    return {"T": got["T"]}
