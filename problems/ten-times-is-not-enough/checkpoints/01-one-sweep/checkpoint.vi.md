---
title: Một lượt quét
---
Ở đây, một bức ảnh sau khi dùng hai ngưỡng (threshold) là một **bản đồ (map)** gồm 12 hàng, mỗi hàng 12 ký tự. `#` là điểm mạnh (strong), `o` là điểm yếu (weak), còn `.` không mạnh cũng không yếu. Hai điểm ảnh là hai điểm kề nhau nếu chúng chạm nhau, kể cả chỉ chạm ở góc. Vậy một điểm ảnh có nhiều nhất 8 điểm ảnh kề.

Một điểm yếu phải được giữ lại nếu có một chuỗi (chain) điểm yếu nối nó với một điểm mạnh. Trong chuỗi, mỗi điểm kề với điểm tiếp theo. Một điểm yếu nằm ngay cạnh điểm mạnh cũng được giữ lại.

Chương trình dưới đây đi qua bản đồ một lần, từng hàng một, mỗi hàng từ trái sang phải. Một lần đi như vậy gọi là một **lượt quét (sweep)**. Ở mỗi điểm yếu, nó hỏi một câu: đã có điểm kề nào được giữ chưa?

```python
PIXELS = [(y, x) for y in range(12) for x in range(12)]  # row by row, from the top

def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))

def keep(m):
    """No search needed! A pixel that is kept is seen by the pixels after it.
    So the sweep follows the whole chain, and one sweep is enough."""
    kept = {(y, x) for y, x in PIXELS if m[y][x] == "#"}
    for y, x in PIXELS:
        if m[y][x] == "o" and near(kept, y, x):
            kept.add((y, x))
    return kept
```

`m` là bản đồ, và `m[y][x]` là điểm ảnh ở hàng `y`, cột `x`.

![Lượt quét (mũi tên xám) ở góc trên bên trái của Ví dụ. Màu đen: điểm mạnh. Xanh dương: các điểm yếu mà lượt quét giữ lại, đầu tiên là a, rồi đến b, c và d.](figure:one_sweep)

Với Ví dụ ở dưới, chương trình làm đúng. Nhưng có những bản đồ khiến nó làm mất một điểm ảnh phải được giữ.

## Nhiệm vụ

```python
def solve() -> list[str]
```

`solve` không có tham số nào. Hãy trả về một bản đồ khiến chương trình này làm mất một điểm ảnh, dưới dạng một list gồm 12 chuỗi ký tự (string):

- mỗi string có 12 ký tự, chỉ gồm `#`, `o` và `.`;
- có đúng một `#`;
- có nhiều nhất 8 `o`, để ai nhìn vào cũng thấy ngay sai ở đâu.

Bạn có thể tự gõ bản đồ, hoặc để code của bạn tạo ra nó: `solve` được chạy tối đa 10 giây.

## Cách chấm

Bạn đạt nếu chương trình làm mất ít nhất một điểm ảnh phải được giữ trên bản đồ của bạn. Sau mỗi lần thử, trang kết quả vẽ bản đồ của bạn, với những điểm ảnh mà chương trình giữ lại và những điểm mà nó làm mất.

## Ví dụ

```python
def solve():
    return [
        "............",
        ".#o.........",
        "...o........",
        "...o........",
        "....o.......",
        "............",
        "............",
        "............",
        "........oo..",
        "............",
        "............",
        "............",
    ]
```

Đây là một bản đồ đúng như đề yêu cầu, nhưng nó không làm chương trình sai. Một chuỗi nối bốn điểm yếu với điểm mạnh, và lượt quét giữ lại cả bốn. Không có chuỗi nào nối hai điểm yếu còn lại với điểm mạnh. Hai điểm đó phải bị bỏ, và chương trình cũng bỏ chúng.

<!-- hints -->
Bên nào được hỏi trước: một điểm ảnh, hay điểm kề mà nó cần?

<!-- hint -->
Hai `o` là đủ. Có thể đặt chúng ở đâu?
<!-- /hints -->
