---
title: Mười hai lượt quét
---
Tác giả đã sửa chương trình:

```python
PIXELS = [(y, x) for y in range(12) for x in range(12)]  # row by row, from the top

def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))

def keep(m):
    """Thank you for your map! A chain can run against my sweep.
    So now I sweep forward and backward, and I do it six times, to be safe.
    I tried 10,000 random maps, and it was right on every one."""
    kept = {(y, x) for y, x in PIXELS if m[y][x] == "#"}
    for _ in range(6):
        for y, x in PIXELS + PIXELS[::-1]:  # forward, then backward
            if m[y][x] == "o" and near(kept, y, x):
                kept.add((y, x))
    return kept
```

Mỗi bản đồ (map) trong 10 000 bản đồ đó có một điểm mạnh (strong), và số điểm yếu (weak) thì từ vài điểm đến hơn một nửa bản đồ. Chương trình đúng thật trên tất cả các bản đồ đó. Hãy tìm một bản đồ khiến nó sai.

## Thế nào là một lượt quét

Một lần đi qua tất cả các điểm ảnh là một lượt quét (sweep). Lượt thứ nhất là lượt **quét xuôi (forward)**: từng hàng một, từ góc trên bên trái đến góc dưới bên phải. Lượt thứ hai là lượt **quét ngược (backward)**: vẫn đường đó nhưng đi ngược lại, từ góc dưới bên phải về góc trên bên trái. Lượt thứ ba lại là quét xuôi, và cứ thế. Vậy chương trình này quét 12 lượt.

Bản đồ của bạn **cần** 5 lượt quét nếu lượt thứ năm giữ lại điểm ảnh cuối cùng trong số những điểm phải được giữ.

![Một bản đồ cần 2 lượt quét. Xanh dương: được giữ ở lượt quét xuôi. Cam: được giữ ở lượt quét ngược. Con số cho biết đó là lượt thứ mấy.](figure:two_sweeps)

## Nhiệm vụ

```python
def solve() -> list[str]
```

`solve` không có tham số nào. Hãy trả về một bản đồ cần hơn 12 lượt quét, dưới dạng một list gồm 12 chuỗi ký tự (string):

- mỗi string có 12 ký tự, chỉ gồm `#`, `o` và `.`;
- có đúng một `#`;
- có bao nhiêu `o` cũng được.

Bạn có thể tự gõ bản đồ, hoặc để code của bạn tạo ra nó: `solve` được chạy tối đa 10 giây.

## Cách chấm

Điểm số của bạn là số lượt quét mà bản đồ của bạn cần. Bạn đạt khi có từ **13 lượt quét** trở lên, vì khi đó chương trình dừng quá sớm và làm mất một điểm ảnh. Càng nhiều càng tốt: bạn làm được bao nhiêu? Sau mỗi lần thử, trang kết quả cho thấy từng điểm ảnh được giữ ở lượt quét thứ mấy.

## Ví dụ

```python
def solve():
    return [
        "............",
        "..o.........",
        "...o........",
        "...o........",
        "....o#......",
        "............",
        "............",
        "............",
        "............",
        "............",
        "............",
        "............",
    ]
```

Đây là bản đồ trong hình. Lượt thứ nhất chỉ giữ lại điểm ảnh nằm cạnh điểm mạnh, và lượt thứ hai giữ lại ba điểm kia. Bản đồ cần 2 lượt quét, nên điểm số của nó là 2, và nó không làm chương trình sai.

<!-- hints -->
Trên trang kết quả, các con số tăng lên ở chỗ nào?

<!-- hint -->
Thêm một lượt quét thì tốn ít nhất mấy `o`?

<!-- hint -->
Chuỗi của bạn có lối đi tắt nào không?
<!-- /hints -->
