"""scatter-add, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Scatter-add", "vi": "Cộng dồn theo chỉ số (scatter-add)"}
ALSO = ["scatter", "np.add.at", "index_add", "unbuffered add"]

TEXT = {
    "en": r"""**Scatter-add** adds each value to the place its index names. Adding ones counts: place $j$ holds how often $j$ occurs, in any order.

- `np.bincount(idx, minlength=n)` counts from zero. Without `minlength`, the result ends at the largest index.
- `np.add.at(out, idx, 1)` adds to what `out` holds.

With $n$ columns, a pair $(i, j)$ becomes one index, $i \cdot n + j$; `divmod(index, n)` goes back.

`np.minimum.at` and `np.maximum.at` keep extremes: start the minimum high, the maximum low.

**The trap.** `out[idx] += 1` adds only 1 to a place, even if its index repeats.""",
    "vi": r"""**Scatter-add** cộng từng giá trị vào đúng vị trí mà chỉ số của nó chỉ tới. Cộng toàn số 1 thì thành đếm: vị trí $j$ nhận số lần $j$ xuất hiện, bất kể thứ tự.

- `np.bincount(idx, minlength=n)` đếm từ 0. Không có `minlength` thì kết quả dừng ở chỉ số lớn nhất.
- `np.add.at(out, idx, 1)` cộng thêm vào số đang có trong `out`.

Với $n$ cột, cặp $(i, j)$ gộp thành một chỉ số, $i \cdot n + j$; tách lại bằng `divmod(index, n)`.

`np.minimum.at` và `np.maximum.at` giữ giá trị nhỏ nhất và lớn nhất: khởi tạo cái đầu thật lớn, cái sau thật nhỏ.

**Chỗ dễ sai.** `out[idx] += 1` chỉ cộng 1 vào mỗi vị trí, dù chỉ số của nó lặp lại.""",
}
