Một máy ảnh nhìn từ trên xuống một mặt bàn có vài đồng xu. Hãy đếm chúng. Độ sáng tách được đồng xu khỏi mặt bàn, nhưng vụn bánh cũng sáng như đồng xu: chỉ có kích thước mới phân biệt được hai thứ này. Đếm tế bào dưới kính hiển vi hay đếm viên thuốc trên khay cũng là việc như vậy.

![Một ảnh, và độ sáng dọc theo hàng nét đứt của nó. Đỉnh của vụn bánh cao gần bằng đỉnh của đồng xu, nhưng hẹp hơn nhiều.](figure:one_row)

Mỗi ảnh chụp các đồng xu tròn, sáng, trên một mặt bàn tối hơn: chúng là những hình tròn đặc có bán kính từ 8 đến 20 điểm ảnh, không bao giờ chồng lên nhau hay chạm nhau. Ánh sáng không đều (mặt bàn sáng hơn ở một phía), ảnh có nhiễu cảm biến (sensor noise), và có thể có vài vụn bánh: những đốm sáng nhỏ xíu, rộng vài điểm ảnh, **không phải** là đồng xu.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Trả về một mảng số nguyên kích thước `(B,)`: số đồng xu trong mỗi ảnh (từ 0 đến 15).

## Cách chấm

Một test đạt nếu số đếm đúng hoàn toàn trên ít nhất 95% số ảnh của test đó.

## Ghi chú

Một quy trình thường gặp: lấy ngưỡng (threshold), gán nhãn các [thành phần liên thông (connected components)](concept:connected-components), rồi loại những thành phần quá nhỏ so với một đồng xu. Ở bài này, một ngưỡng chung cho cả ảnh là đủ, nhưng hãy nghĩ xem vì sao ánh sáng không đều có thể làm hỏng cách này.

Hai bài `otsu-threshold` và `connected-components` là nền tảng cho bài này. [Phương pháp Otsu](concept:otsu-threshold) là một cách chọn ngưỡng; hãy nghĩ xem nó cho kết quả gì khi ảnh có rất ít đồng xu, hoặc không có đồng xu nào.
