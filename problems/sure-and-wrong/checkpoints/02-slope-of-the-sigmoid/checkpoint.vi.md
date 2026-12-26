---
title: Độ dốc của hàm sigmoid
label_slope: "Độ dốc của hàm sigmoid tại điểm số $z = \ln {{ k }}$"
label_zs: "Hai điểm số mà tại đó độ dốc của hàm sigmoid là ${{ show.s }}$, theo thứ tự nào cũng được"
---
Việc huấn luyện dời điểm số (score) của một bức ảnh theo từng bước nhỏ. Một bước nhỏ của điểm số làm gì với xác suất? Độ dốc (slope) của hàm sigmoid cho bạn biết: nó là thay đổi của $p$ ứng với mỗi 1 mà điểm số tăng thêm. Nói cách khác, nó là đạo hàm (derivative) của

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
$$

tính theo $z$.

Bạn cần một độ dốc chưa gặp, và nó dễ nhất trong tất cả. **Độ dốc của $e^x$ là chính $e^x$.** Ở chỗ đường cong này cao 20, độ dốc của nó là 20. Không cơ số nào khác có tính chất này: đó là điều đặc biệt của số $e$.

![Hàm sigmoid, và điểm số $\ln {{ k }}$ trên đó.](figure:your_score)

## Cần nộp

- Độ dốc của hàm sigmoid tại điểm số $z = \ln {{ k }}$.
- Hai điểm số mà tại đó độ dốc của hàm sigmoid là ${{ show.s }}$, theo thứ tự nào cũng được.

<!-- hints -->
$1 + e^{-z}$, mũ mấy?

<!-- hint -->
Độ dốc, viết chỉ theo $p$?
<!-- /hints -->
