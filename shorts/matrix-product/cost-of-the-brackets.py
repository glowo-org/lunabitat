"""How many multiplications A(Bx) takes."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8


def make(rng):
    n = int(rng.choice([3, 4, 5, 10, 20, 30, 50, 100]))
    return {"n": n, "both": 2 * n * n, "one": n * n, "product_first": n**3 + n * n}


def check(p):
    # go through both products and count
    n, count = p["n"], 0
    for _ in ("Bx", "A(Bx)"):
        for _row in range(n):
            count += sum(1 for _entry in range(n))
    assert count == p["both"]


ASK = {
    "en": "$A$ and $B$ have {{ n }} rows and {{ n }} columns, and $x$ has {{ n }} entries. You compute $ABx$ as $A(Bx)$. How many multiplications of two numbers does that take?",
    "vi": "$A$ và $B$ có {{ n }} hàng và {{ n }} cột, còn $x$ có {{ n }} phần tử. Bạn tính $ABx$ theo cách $A(Bx)$. Cần bao nhiêu phép nhân hai số?",
}
ANSWER = "both"
SLIPS = [
    ("one", {"en": "That is only one matrix times a vector. There are two of them: $Bx$, then $A$ times the result.", "vi": "Đó mới là một lần ma trận nhân vectơ. Có hai lần: $Bx$, rồi $A$ nhân với kết quả."}),
    ("product_first", {"en": "That is the cost of $(AB)x$: the product $AB$ alone takes ${{ n }}^3$. With $A(Bx)$ you never compute $AB$.", "vi": "Đó là số phép nhân của $(AB)x$: riêng tích $AB$ đã cần ${{ n }}^3$. Với $A(Bx)$, bạn không hề tính $AB$."}),
]
WHY = {
    "en": "Each of the {{ n }} entries of $Bx$ takes {{ n }} multiplications, and $A$ times that vector costs the same again: $2 \\cdot {{ n }}^2 = {{ both }}$. $(AB)x$ gives the same result, but takes ${{ n }}^3 + {{ n }}^2$.",
    "vi": "Mỗi phần tử trong {{ n }} phần tử của $Bx$ cần {{ n }} phép nhân, và $A$ nhân với vectơ đó lại cần chừng ấy nữa: $2 \\cdot {{ n }}^2 = {{ both }}$. Tính $(AB)x$ thì cũng ra kết quả đó, nhưng cần ${{ n }}^3 + {{ n }}^2$ phép nhân.",
}
HINTS = [
    {"en": "With these brackets, what do you compute first, and is it a matrix or a vector?",
     "vi": "Với cách đặt ngoặc này, bạn tính gì trước, và kết quả là ma trận hay vectơ?"},
    {"en": "Both steps are a matrix times a vector. Each entry of the result takes one whole row times that vector.",
     "vi": "Cả hai bước đều là ma trận nhân vectơ. Mỗi phần tử của kết quả cần cả một hàng nhân với vectơ đó."},
]
