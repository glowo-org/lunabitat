Trước khi nắn phẳng một tờ giấy bằng phép biến đổi homography (xem *Homography from Point Matches*), ứng dụng quét tài liệu trên điện thoại cần biết bốn góc của tờ giấy. Hãy tìm chúng: từ ảnh chụp, tạo một [mặt nạ (mask) sạch](concept:classical-segmentation-pipelines) của tờ giấy, rồi từ mặt nạ tìm ra bốn điểm theo một thứ tự cố định. Mỗi góc chỉ là một điểm: vài điểm ảnh sai trong mặt nạ có thể làm nó lệch đi, còn bước làm sạch có thể làm góc bị bo tròn.

Mỗi ảnh chụp một tờ giấy sáng trên mặt bàn có vân, tối hơn, nhìn gần như thẳng từ trên xuống: tờ giấy xoay nhiều nhất 20° và hơi méo do phối cảnh (perspective). Trả về các góc của nó dưới dạng toạ độ điểm ảnh $(x, y)$ ($x$ = cột, $y$ = hàng), theo thứ tự sau:

1. **TL** (top left, trên bên trái): góc có $x + y$ nhỏ nhất
2. **TR** (top right, trên bên phải): góc có $x - y$ lớn nhất
3. **BR** (bottom right, dưới bên phải): góc có $x + y$ lớn nhất
4. **BL** (bottom left, dưới bên trái): góc có $x - y$ nhỏ nhất

![Một tờ giấy xoay khoảng 12°. Mọi điểm trên cùng một đường xanh dương có $x + y$ bằng nhau, mọi điểm trên cùng một đường cam có $x - y$ bằng nhau.](figure:four_corners)

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 20$, $200 \le H, W \le 600$.
- Trả về một mảng kích thước `(B, 4, 2)` chứa toạ độ các góc.

## Cách chấm

Một ảnh được tính là đúng nếu cả bốn góc đều cách góc thật không quá 3 điểm ảnh. Một test đạt nếu ít nhất 95% số ảnh của test đó đúng.

## Ghi chú

Thứ tự ở trên đặt tên cho bốn góc mà bạn đã có sẵn. Liệu $x + y$ và $x - y$ có giúp bạn tìm ra chính các góc đó trong mặt nạ không?

Ở bài này, tờ giấy xoay nhiều nhất 20°. Nếu nó xoay 45°, rồi hơn nữa, thì bốn cái tên kia sẽ ra sao?
