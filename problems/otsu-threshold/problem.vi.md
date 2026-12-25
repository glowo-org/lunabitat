Để tách vật khỏi nền (background) bằng một ngưỡng (threshold) duy nhất cho cả ảnh, **phương pháp Otsu** chọn ngưỡng làm cho hai lớp điểm ảnh khác nhau rõ nhất. Bạn không phải tự chọn con số nào: [biểu đồ tần suất (histogram)](concept:histograms-and-tone-curves) của ảnh quyết định, nên cùng một đoạn code dùng được cho cả ảnh tối lẫn ảnh sáng.

Với ngưỡng $t$, lớp 0 gồm các điểm ảnh có giá trị $\le t$, lớp 1 gồm các điểm ảnh còn lại. Gọi $\omega_0, \omega_1$ là tỉ lệ điểm ảnh của mỗi lớp, $\mu_0, \mu_1$ là giá trị trung bình của mỗi lớp. Phương sai giữa hai lớp (between-class variance) là

$$
\sigma_b^2(t) = \omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2
$$

(bằng 0 nếu một trong hai lớp rỗng). Hãy tìm một $t$ trong $[0, 255]$ cho $\sigma_b^2(t)$ lớn nhất.

![Một biểu đồ tần suất có hai ngọn đồi, bên dưới là $\sigma_b^2(t)$ của mọi $t$. Đường cong cao nhất ở ngưỡng nằm giữa hai ngọn đồi. Hai tam giác chỉ hai giá trị trung bình.](figure:two_hills)

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> int
```

- `image` có kích thước `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Trả về ngưỡng, là một số nguyên.

## Cách chấm

Mọi $t$ có $\sigma_b^2(t)$ lệch so với giá trị lớn nhất không quá $10^{-9}$ (sai số tương đối) đều được chấp nhận, nên khi nhiều ngưỡng cho kết quả bằng nhau, bạn chọn ngưỡng nào cũng được.

## Ví dụ

```python
image = np.array([[10, 10, 200, 200]], np.uint8)
solve(image)  # any t in [10, 199] gives the maximum; 10 is a fine answer
```

## Ghi chú

Duyệt lại toàn bộ điểm ảnh cho từng ngưỡng trong 256 ngưỡng thì quá chậm. Chỉ cần biểu đồ tần suất là đủ để tính mọi $\sigma_b^2(t)$.
