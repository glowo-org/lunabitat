---
title: Count the Coins
---
Đếm thuốc trên khay, đếm tế bào dưới kính hiển vi: đếm đồ vật trong ảnh là việc hằng ngày của thị giác máy tính. Ở bài này, máy ảnh nhìn từ trên xuống một mặt bàn, và bạn đếm số đồng xu.

![Trên: một ảnh có 7 đồng xu. Dưới: độ sáng của các điểm ảnh (pixel) dọc theo đường màu đỏ.](figure:scene_and_line)

Đồng xu là những hình tròn sáng, bán kính từ 8 đến 20 điểm ảnh. Giữa hai đồng xu luôn có một khoảng mặt bàn, và đồng xu nào cũng nằm trọn trong ảnh. Có bốn điều làm việc đếm trở nên khó:

- **Ánh sáng không đều.** Mặt bàn có một phía sáng hơn: trên biểu đồ, độ sáng của nó tăng dần từ trái sang phải.
- **Nhiễu.** Cảm biến cộng thêm một sai số ngẫu nhiên nhỏ vào từng điểm ảnh, nên trên biểu đồ không có đoạn nào phẳng.
- **Vụn bánh.** Đó là những đốm chỉ rộng vài điểm ảnh, **không phải** đồng xu, nhưng cũng sáng như đồng xu.
- **Có khi không có đồng xu nào.** Một số ảnh chỉ có mặt bàn, với nhiễu và có thể có thêm vụn bánh.

**Từ độ sáng đến các mảnh.** Hãy chọn một mức sáng làm **ngưỡng** (threshold): điểm ảnh nào sáng hơn ngưỡng thì thành 1, còn lại thành 0. Kết quả là một **mặt nạ** (mask). Mỗi mảnh của mặt nạ là một **thành phần liên thông** (connected component): một nhóm điểm ảnh bằng 1 mà từ điểm này bạn đi được tới mọi điểm khác trong nhóm, mỗi bước sang trái, sang phải, lên hoặc xuống, và không bao giờ giẫm lên số 0.

![Mặt nạ của cùng một ảnh với ba ngưỡng. Màu đen là 0. Mỗi thành phần liên thông có một màu, và các màu được dùng lại.](figure:three_masks)

Ngưỡng quá thấp thì phía sáng của mặt bàn nối nhiều đồng xu thành một mảnh. Ngưỡng quá cao thì phần lớn đồng xu vỡ vụn. Ở khoảng giữa, mỗi đồng xu là một mảnh, nhưng có tới 12 mảnh cho 7 đồng xu: năm vụn bánh cũng bị đếm (vụn thứ sáu nằm trên một đồng xu).

Bài này không có công thức nào để viết thành code: cách làm do bạn chọn.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Trả về một mảng số nguyên kích thước `(B,)`: số đồng xu trong mỗi ảnh (từ 0 đến 15).

## Cách chấm

Một test được tính là đạt nếu bạn đếm đúng hoàn toàn ở ít nhất 95% số ảnh của nó. Với test có ít hơn 20 ảnh, điều đó nghĩa là phải đúng tất cả.

## Ghi chú

Cách làm thường gặp: lấy ngưỡng, đánh nhãn các thành phần liên thông, rồi bỏ những thành phần quá nhỏ, không thể là đồng xu. Ở bài này, một ngưỡng chung cho cả ảnh là đủ, nhưng hãy nghĩ xem vì sao cách đó có thể hỏng khi ánh sáng lệch nhiều hơn. *Otsu's Threshold* lúc nào cũng chia các điểm ảnh thành hai nhóm: nó sẽ làm gì khi ảnh không có đồng xu nào, hoặc chỉ có một? *Connected Components* cho bạn các mảnh.
