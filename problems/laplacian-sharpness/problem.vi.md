---
title: Blur Detection by Laplacian Variance
---
Bức ảnh này có nét không? Máy ảnh tự hỏi câu đó khi lấy nét tự động (autofocus), trong lúc ống kính đang xoay. Chương trình loại bỏ các khung hình mờ của một video cũng vậy.

![Một hàng lấy từ một ảnh mà mọi hàng đều giống nhau, có một cạnh (edge) ở giữa: lúc còn nét, rồi sau khi làm mờ. Mỗi lần làm mờ thay từng điểm ảnh bằng trung bình của nó và hai điểm ảnh bên trái, bên phải. Bên dưới là độ sáng của hàng, vẽ thành đường, và các đáp ứng của Laplacian, được giải thích ngay sau đây.](figure:edge_blurred)

Nhìn các đường độ sáng: làm mờ biến một bước nhảy thành một con dốc. Vậy ta cần một con số cho mỗi ảnh, lớn khi độ sáng thay đổi đột ngột và nhỏ khi nó thay đổi từ từ.

**Laplacian** so một điểm ảnh (pixel) với bốn điểm ảnh kề nó và cho ra một con số, gọi là **đáp ứng** (response):

$$
\text{đáp ứng} = \text{trên} + \text{dưới} + \text{trái} + \text{phải} - 4 \cdot \text{giữa}
$$

Đây chính là kernel 3×3 `[[0, 1, 0], [1, -4, 1], [0, 1, 0]]` đặt tâm vào điểm ảnh: nhân mỗi số với điểm ảnh nằm dưới nó, rồi cộng lại.

![Kernel ở ba chỗ: nó đọc năm điểm ảnh nằm trong đường viền tím.](figure:three_places)

Ở vùng phẳng và trên dốc đều, các điểm ảnh kề bù trừ nhau quanh điểm giữa, nên đáp ứng bằng 0. Sát một bước nhảy thì có một điểm ảnh kề sáng hơn hẳn mà không có gì bù lại. Vậy Laplacian chỉ lên tiếng ở nơi độ dốc thay đổi.

**Chỉ tính các điểm ảnh bên trong.** Điểm ảnh ở rìa ảnh thiếu ít nhất một điểm ảnh kề, nên không có đáp ứng. Chỉ dùng các hàng $1, \dots, H-2$ và các cột $1, \dots, W-2$, không đệm thêm gì quanh ảnh (padding).

**Vì sao lại là phương sai.** Quay lại hình đầu tiên. Mọi hàng đều giống nhau, nên điểm trên và điểm dưới bằng điểm giữa, và đáp ứng chỉ còn là $\text{trái} + \text{phải} - 2 \cdot \text{giữa}$. Nó dương ở phía tối của cạnh và âm ở phía sáng. Hai phía triệt tiêu nhau: trung bình bằng 0 ở cả ba ảnh và không cho biết gì về độ nét. Nhưng ảnh càng mờ thì các đáp ứng càng ít phân tán, và **phương sai** (variance) đo đúng độ phân tán đó.

Hãy dùng **phương sai tổng thể** (population variance): chia cho số lượng $n$, không phải cho $n - 1$. Với các đáp ứng $r_1, \dots, r_n$ của một ảnh, có trung bình $\bar r$:

$$
\text{phương sai} = \frac{1}{n} \sum_{k=1}^{n} (r_k - \bar r)^2
$$

Hàng còn nét có 8 điểm ảnh, nên có $n = 6$ đáp ứng: $0, 0, 0.9, -0.9, 0, 0$. Phương sai là $(0.9^2 + 0.9^2) / 6 = 0.27$; nếu chia cho 5 thì ra 0.324. Một ảnh 3×3 chỉ có một đáp ứng, nên phương sai của nó bằng 0.

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W)`: $B$ ảnh xám, giá trị trong $[0, 1]$, $1 \le B \le 50$, $3 \le H, W \le 1024$.
- Trả về một mảng `(B,)`: phương sai của Laplacian của từng ảnh.

## Ví dụ

```python
flat = np.full((5, 5), 0.5)
checker = (np.indices((5, 5)).sum(0) % 2).astype(float)
solve(np.stack([flat, checker]))
# [0, 15.802…]: the responses are ±4, five of one sign and four of the other
```

![`checker` và các đáp ứng của nó. Chỉ 9 điểm ảnh bên trong (khung tím) có đáp ứng.](figure:example_checker)

Điểm ảnh chính giữa bằng 0 và bốn điểm ảnh kề nó bằng 1, nên đáp ứng của nó là $4 - 4 \cdot 0 = 4$. Trung bình của chín đáp ứng là $(5 \cdot 4 - 4 \cdot 4) / 9 = 4/9$, lần này không bằng 0, nên đừng quên trừ nó đi: quên thì bạn sẽ ra 16.

## Ghi chú

Các điểm ảnh kề trên, dưới, trái, phải của mọi điểm ảnh bên trong là bốn lát cắt (slice) của ảnh, mỗi lát lệch đi một điểm ảnh: không cần vòng lặp nào.
