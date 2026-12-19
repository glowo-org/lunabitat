Một máy ảnh nhìn từ trên xuống một mặt bàn có vài đồng xu. Chương trình của bạn cho biết có bao nhiêu đồng xu. Đếm tế bào dưới kính hiển vi hay đếm viên thuốc trên khay cũng là việc này: tìm những vật bạn muốn đếm, và bỏ qua mọi thứ khác.

![Một ảnh. Trong ảnh có năm đồng xu; các đốm nhỏ xíu là vụn bánh và không được tính. Đường nét đứt màu tím đánh dấu hàng pixel mà hình tiếp theo đi dọc theo.](figure:table)

Một ảnh có thể có những thứ sau:

- **Đồng xu** là các hình tròn đặc, sáng, bán kính từ 8 đến 20 pixel, nằm trên mặt bàn tối hơn. Chúng không bao giờ chồng lên nhau hay chạm nhau.
- **Vụn bánh** là các đốm sáng nhỏ xíu, rộng vài pixel. Chúng **không phải** là đồng xu. Một ảnh có vài vụn bánh, hoặc không có vụn nào.
- **Ánh sáng không đều** làm mặt bàn sáng hơn ở một phía. Phía sáng thay đổi theo từng ảnh.
- **Nhiễu cảm biến** (sensor noise) làm giá trị của mỗi pixel lệch đi một chút, lên hoặc xuống.

Bây giờ hãy đi dọc theo hàng nét đứt, từ trái sang phải, và vẽ độ sáng của từng pixel:

![Phía trên là một dải của ảnh quanh hàng nét đứt. Phía dưới là độ sáng dọc theo hàng đó. Hãy so sánh ba đỉnh: đỉnh của vụn bánh cao gần bằng đỉnh của các đồng xu, nhưng hẹp hơn nhiều.](figure:brightness_along_row)

Trước hết hãy nhìn các đoạn màu xám. Đó là mặt bàn: đường này rung lên xuống vì nhiễu, và cao dần về bên phải vì ánh sáng. Sau đó hãy nhìn ba đỉnh. Độ sáng tách được đồng xu khỏi mặt bàn, nhưng không tách được đồng xu với vụn bánh.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Trả về một mảng số nguyên kích thước `(B,)`: số đồng xu trong mỗi ảnh (từ 0 đến 15).

## Cách chấm

Một test đạt nếu số đếm đúng hoàn toàn trên ít nhất 95% số ảnh của test đó.

## Ghi chú

Bạn tự chọn phương pháp. Một quy trình thường gặp có ba bước:

1. **Lấy ngưỡng** (threshold) cho ảnh: giữ lại các pixel sáng hơn một giá trị nào đó. Bạn được một mặt nạ (mask), có giá trị `True` ở các pixel sáng. Ở bài này, một ngưỡng chung cho cả ảnh là dùng được, nhưng hãy nghĩ xem vì sao ánh sáng không đều có thể khiến nó không còn dùng được.
2. **Gán nhãn các thành phần liên thông** (connected components) của mặt nạ: mỗi nhóm pixel sáng chạm nhau trở thành một cụm.
3. **Loại** các cụm quá nhỏ so với một đồng xu, rồi đếm các cụm còn lại.

![Mặt nạ của ảnh đầu tiên, và các cụm liền nhau của nó, có đánh số. Có chín cụm nhưng chỉ có năm đồng xu, nên đếm số cụm là chưa đủ.](figure:mask_and_pieces)

Hai bài tầng 1 *Otsu's Threshold* và *Connected Components* là những mảnh ghép để làm bài này.
