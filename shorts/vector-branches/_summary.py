"""vector-branches, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Branches on arrays", "vi": "Rẽ nhánh trên mảng"}
ALSO = ["np.where", "np.select", "boolean mask", "vectorized if", "conditional selection"]

TEXT = {
    "en": r"""**Branching on an array** picks each element's value by a mask. A Python `if` decides once: an array of several values raises an error.

- `np.where(mask, a, b)` takes `a` where `True`, else `b`.
- `np.where(m1, a, np.where(m2, b, c))`: the first true mask wins, like `elif`.
- `m1 & m2` needs both, `m1 | m2` at least one.

**The trap.** Every branch is computed for every element, chosen or not. Make the divisor safe first:

`safe = np.where(d > 0, d, 1)`

`np.where(d > 0, n / safe, 0)`""",
    "vi": r"""**Rẽ nhánh trên mảng** là dùng mask để chọn giá trị cho từng phần tử. `if` của Python chỉ quyết định một lần, nên đưa mảng nhiều phần tử vào thì báo lỗi.

- `np.where(mask, a, b)` lấy `a` ở nơi mask là `True`, còn lại lấy `b`.
- `np.where(m1, a, np.where(m2, b, c))`: mask nào `True` trước thì được chọn, như `elif`.
- `m1 & m2` cần cả hai cùng đúng, `m1 | m2` cần ít nhất một.

**Chỗ dễ sai.** Nhánh nào cũng được tính cho mọi phần tử, dù có được chọn hay không. Vì vậy trước khi chia cho $d$ phải thay các số 0:

`safe = np.where(d > 0, d, 1)`

`np.where(d > 0, n / safe, 0)`""",
}
