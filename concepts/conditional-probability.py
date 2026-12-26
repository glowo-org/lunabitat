"""conditional-probability: the probability of B once A is known: keep only the cases of A, and divide by what they have together."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Conditional probability", "vi": "Xác suất có điều kiện (conditional probability)"}
ALSO = ["conditioning", "probability of B given A", "multiplication rule", "product rule of probability",
        "chain rule of probability"]

TEXT = {
    "en": r"""The **conditional probability** $P(B \mid A)$ is the probability of $B$ once you know that $A$ has happened. Read the bar as "given".

Keep only the cases where $A$ happens. They are the whole now, so divide by their probability, $P(A)$:

$$
P(B \mid A) = \frac{P(A \text{ and } B)}{P(A)}
$$

For example, take one of 20 books without looking. 8 are novels, and 6 of these are paperbacks. If you know that you hold a novel, only 8 books are left, so

$$
P(\text{paperback} \mid \text{novel}) = \frac{6/20}{8/20} = \frac{6}{8} = 0.75
$$

![The 20 books, twice. Blue: paperbacks. Empty frames: books that are ruled out.](figure:books)

Among the cases of $A$, the probabilities add up to 1 again: $P(\text{not } B \mid A) = 1 - P(B \mid A)$, here 0.25.

Multiplied by $P(A)$, the rule gives the probability that both happen, a share of a share:

$$
P(A \text{ and } B) = P(A) \cdot P(B \mid A)
$$

Here $0.4 \cdot 0.75 = 0.3$: 6 books out of 20. For a third event, multiply by $P(C \mid A \text{ and } B)$.

**The trap.** $P(B \mid A)$ is not $P(A \mid B)$. Of the 10 paperbacks, 6 are novels, so $P(\text{novel} \mid \text{paperback})$ is 0.6: the same 6 books, but another whole.""",
    "vi": r"""**Xác suất có điều kiện (conditional probability)** $P(B \mid A)$ là xác suất của biến cố (event) $B$ khi đã biết $A$ xảy ra. Dấu gạch đọc là "khi biết".

Chỉ giữ lại các trường hợp mà $A$ xảy ra. Bây giờ chúng là toàn bộ, nên hãy chia cho xác suất của chúng, $P(A)$:

$$
P(B \mid A) = \frac{P(A \text{ và } B)}{P(A)}
$$

Ví dụ, rút một trong 20 cuốn sách mà không nhìn. 8 cuốn là tiểu thuyết, và 6 trong số đó có bìa mềm. Nếu biết mình đang cầm một cuốn tiểu thuyết thì chỉ còn 8 cuốn, nên

$$
P(\text{bìa mềm} \mid \text{tiểu thuyết}) = \frac{6/20}{8/20} = \frac{6}{8} = 0.75
$$

![20 cuốn sách, vẽ hai lần. Xanh dương: sách bìa mềm. Khung trống: những cuốn đã bị loại.](figure:books)

Trong các trường hợp của $A$, các xác suất cộng lại vẫn bằng 1: $P(\text{không } B \mid A) = 1 - P(B \mid A)$, ở đây là 0.25.

Nhân với $P(A)$, quy tắc này cho xác suất để cả hai cùng xảy ra, một phần của một phần:

$$
P(A \text{ và } B) = P(A) \cdot P(B \mid A)
$$

Ở đây $0.4 \cdot 0.75 = 0.3$: 6 trong 20 cuốn. Với biến cố thứ ba, nhân thêm $P(C \mid A \text{ và } B)$.

**Chỗ dễ sai.** $P(B \mid A)$ không phải là $P(A \mid B)$. Trong 10 cuốn bìa mềm có 6 cuốn tiểu thuyết, nên $P(\text{tiểu thuyết} \mid \text{bìa mềm})$ là 0.6: vẫn 6 cuốn đó, nhưng toàn bộ thì đã khác.""",
}

WORDS = {
    "en": {"novel": "novels", "other": "others", "given_novel": "given: a novel", "given_soft": "given: a paperback", "of": "{a} of {b}"},
    "vi": {"novel": "tiểu thuyết", "other": "sách khác", "given_novel": "khi biết: tiểu thuyết", "given_soft": "khi biết: bìa mềm", "of": "{a} trong {b}"},
}

#: (columns of four books, how many of them are paperbacks), for the novels and for the others.
GROUPS = [(2, 6), (3, 4)]


def figures(p, lang):
    """Every book as a small upright rectangle, the paperbacks blue; on the left only the novels stay, on the right only the paperbacks."""
    w, rows, wide, tall, step, high, split = WORDS[lang], 4, 17, 23, 26, 31, 14
    panel = 5 * step + split
    f = canvas(2 * panel + 60, 48 + rows * high + 26)
    for k, (title, keep) in enumerate(((w["given_novel"], lambda novel, soft: novel), (w["given_soft"], lambda novel, soft: soft))):
        left = 14 + k * (panel + 40)
        f.note((left + panel / 2 - 4, 10), title, "ink")
        x, kept, both = left, 0, 0
        for novel, (cols, softs), name in zip((True, False), GROUPS, (w["novel"], w["other"])):
            f.note((x + (cols * step - (step - wide)) / 2, 33), name, "gray")
            for i in range(cols * rows):
                soft = i < softs
                a, b = x + i % cols * step, 46 + i // cols * high
                corners = [(a, b), (a + wide, b), (a + wide, b + tall), (a, b + tall)]
                if keep(novel, soft):
                    f.polygon(corners, "blue" if soft else "gray", opacity=0.45 if soft else 0.2, width=1.4)
                    kept, both = kept + 1, both + (novel and soft)
                else:
                    f.polygon(corners, "light", opacity=0, width=1, dashed=True)
            x += cols * step + split
        f.note((left + panel / 2 - 4, 48 + rows * high + 12), w["of"].format(a=both, b=kept), "ink")
    return {"books": f}
