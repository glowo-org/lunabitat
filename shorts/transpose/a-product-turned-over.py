"""The transpose of a product, when one factor is transposed already."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

SETS = ["AB", "PM", "RS", "ABC", "KRD"]


def make(rng):
    names = list(str(rng.choice(SETS)))
    k = int(rng.integers(len(names)))  # the one that is transposed already
    say = lambda order, marked: r"\,".join(n + r"^\top" * (n in marked) for n in order)  # noqa: E731
    others = [n for n in names if n != names[k]]
    back = names[::-1]
    return {"given": say(names, [names[k]]), "names": names, "k": names[k], "right": say(back, others),
            "wrong": [say(names, others), say(back, [names[k]]), say(back, names)]}


def check(p):
    import numpy as np

    rng = np.random.default_rng(2)
    M = {n: rng.integers(-5, 6, (3, 3)) for n in p["names"]}

    def value(text):
        out = np.eye(3, dtype=int)
        for f in text.split(r"\,"):
            out = out @ (M[f[0]].T if "top" in f else M[f[0]])
        return out

    want = value(p["given"]).T
    assert [bool((value(t) == want).all()) for t in [p["right"], *p["wrong"]]] == [True, False, False, False]


ASK = {
    "en": "${{ names | join(', ') }}$ are square matrices. Which product always equals $({{ given }})^\\top$?",
    "vi": "${{ names | join(', ') }}$ là các ma trận vuông. Tích nào luôn bằng $({{ given }})^\\top$?",
}
RIGHT = "${{ right }}$"
WRONG = [
    ("${{ wrong[0] }}$", {"en": "Each factor is transposed, but the order has to be reversed too.", "vi": "Từng thừa số đã được chuyển vị, nhưng còn phải đảo ngược thứ tự."}),
    ("${{ wrong[1] }}$", {"en": "The order is reversed, but the factors themselves were not transposed.", "vi": "Thứ tự đã đảo, nhưng bản thân các thừa số thì chưa được chuyển vị."}),
    ("${{ wrong[2] }}$", {"en": "${{ k }}$ was transposed already. Transposing it again gives ${{ k }}$ back.", "vi": "${{ k }}$ vốn đã được chuyển vị. Chuyển vị lần nữa thì được lại ${{ k }}$."}),
]
WHY = {
    "en": "Transpose every factor and reverse the order: $(AB)^\\top = B^\\top A^\\top$. Transposing twice changes nothing, so ${{ k }}^\\top$ becomes ${{ k }}$.",
    "vi": "Chuyển vị từng thừa số và đảo ngược thứ tự: $(AB)^\\top = B^\\top A^\\top$. Chuyển vị hai lần thì như cũ, nên ${{ k }}^\\top$ trở thành ${{ k }}$.",
}
HINTS = [
    {"en": "When you transpose a product, what happens to each factor, and what happens to their order?",
     "vi": "Khi chuyển vị một tích, điều gì xảy ra với từng thừa số, và với thứ tự của chúng?"},
    {"en": "Follow $(XY)^\\top = Y^\\top X^\\top$, also for longer products. Two transposes on one matrix cancel.",
     "vi": "Làm theo $(XY)^\\top = Y^\\top X^\\top$, tích dài hơn cũng vậy. Hai lần chuyển vị trên một ma trận thì triệt tiêu nhau."},
]
