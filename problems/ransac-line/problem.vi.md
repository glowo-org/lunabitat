[Bình phương tối thiểu (least squares)](concept:least-squares) dùng mọi điểm, nên chỉ một điểm ngoại lai (outlier) nằm xa cũng đủ làm hỏng đường thẳng của nó. **RANSAC** làm ngược lại: vẽ đường thẳng qua đúng hai điểm ngẫu nhiên, rồi đếm xem có bao nhiêu điểm khác ủng hộ đường thẳng đó, tức là nằm gần nó. Với mẫu nhỏ như vậy, nhiều lần lấy sẽ không dính điểm ngoại lai nào. Lặp lại nhiều lần, giữ đường thẳng được nhiều điểm ủng hộ nhất, rồi tinh chỉnh nó trên chính những điểm đã ủng hộ.

Số điểm ủng hộ cho biết mẫu nào tốt, mẫu nào không. Các điểm ngoại lai không cùng nằm gần một đường thẳng nào: một cặp có chứa điểm ngoại lai hầu như luôn cho một đường thẳng được rất ít điểm khác ủng hộ.

![Các điểm ngoại lai màu xám kéo lệch đường bình phương tối thiểu. Đường thẳng qua hai điểm màu tím được nhiều điểm ủng hộ nhất: mọi điểm màu xanh lá đều nằm gần nó.](figure:two_fits)

Bạn nhận được các điểm 2D. Từ 40% đến 70% số điểm nằm gần một đường thẳng (nhiễu khoảng nửa đơn vị); các điểm còn lại nằm rải rác theo phân bố đều trên hình vuông $[0, 100]^2$. Hãy tìm đường thẳng đó.

Trả về đường thẳng dưới dạng $(a, b, c)$ với $a^2 + b^2 = 1$, nghĩa là đường thẳng $a \cdot x + b \cdot y + c = 0$. Dấu của bộ ba này không quan trọng.

## Nhiệm vụ

```python
def solve(points: np.ndarray) -> np.ndarray
```

- `points` có kích thước `(N, 2)`, $50 \le N \le 5000$, toạ độ $(x, y)$ trong $[0, 100]$, hoặc lệch ra ngoài một chút do nhiễu.
- Trả về một mảng kích thước `(3,)`.

## Cách chấm

Bài được chấp nhận nếu góc giữa đường thẳng của bạn và đường thẳng thật nhỏ hơn 1°, và điểm gần $(50, 50)$ nhất trên đường thẳng thật cách đường thẳng của bạn không quá 1 đơn vị.

## Ghi chú

Hãy khớp lại đường thẳng trên những điểm đã ủng hộ (các **điểm khớp (inlier)**) bằng **bình phương tối thiểu toàn phần (total least squares)**, tức là lấy đường thẳng đi qua trung bình của chúng theo [hướng chính (principal direction)](concept:principal-direction) của chúng, thay vì dùng $y = mx + q$, vì dạng này không biểu diễn được đường thẳng đứng.
