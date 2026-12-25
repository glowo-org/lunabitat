**Sai số bình phương trung bình (mean squared error, MSE)** cho biết hai ảnh khác nhau, nhưng không cho biết khác *như thế nào*: một bức ảnh bị làm sáng lên, làm mờ hay thêm nhiễu có thể có cùng một MSE, dù trông rất khác nhau. **Độ tương đồng cấu trúc (structural similarity, SSIM)** khớp với đánh giá của mắt người hơn nhiều. SSIM nhìn cả hai ảnh qua một cửa sổ nhỏ và so sánh ba thứ trong đó:

- **độ sáng**: hai giá trị trung bình;
- **độ tương phản**: hai [phương sai (variance)](concept:variance);
- **cấu trúc**: hai ảnh có cùng tăng, cùng giảm hay không, tức [hiệp phương sai (covariance)](concept:covariance-and-correlation) của chúng.

SSIM bằng 1 khi hai ảnh giống hệt nhau, và là thước đo chất lượng tiêu chuẩn cho khử nhiễu, nén ảnh và siêu phân giải (super-resolution).

![Ba bản sao có cùng MSE. Bản sáng hơn giữ nguyên cấu trúc, bản mờ làm cấu trúc nhoè đi, còn bản nhiễu thêm vào một cấu trúc của riêng nó, ngay cả ở vùng trời phẳng.](figure:same_error)

Dùng một cửa sổ $7 \times 7$ **đều (uniform)**, tức mọi điểm ảnh có trọng số như nhau, tại mọi vị trí hợp lệ (cửa sổ nằm trọn trong ảnh). Với mỗi cửa sổ, gọi $x$ và $y$ là 49 điểm ảnh của hai ảnh:

$$
\mu_x, \mu_y = \text{trung bình} \qquad \sigma_x^2, \sigma_y^2 = \text{phương sai tổng thể (population variance), chia cho 49}
$$

$$
\sigma_{xy} = \text{hiệp phương sai tổng thể (population covariance)}
$$

$$
C_1 = (0.01 \cdot L)^2, \quad C_2 = (0.03 \cdot L)^2, \quad L = 1 \ \text{(giá trị điểm ảnh nằm trong } [0, 1]\text{)}
$$

$$
\mathrm{ssim} = \frac{(2 \mu_x \mu_y + C_1)(2 \sigma_{xy} + C_2)}{(\mu_x^2 + \mu_y^2 + C_1)(\sigma_x^2 + \sigma_y^2 + C_2)}
$$

Các thừa số có $C_1$ so sánh độ sáng, các thừa số có $C_2$ so sánh độ tương phản và cấu trúc.

Trả về trung bình của $\mathrm{ssim}$ trên mọi cửa sổ hợp lệ.

## Nhiệm vụ

```python
def solve(a: np.ndarray, b: np.ndarray) -> float
```

- `a` và `b` có cùng kích thước `(H, W)`, giá trị trong $[0, 1]$, $7 \le H, W \le 1024$.
- Trả về một số duy nhất.

## Ví dụ

```python
a = np.random.default_rng(0).uniform(0, 1, (16, 16))
solve(a, a)        # 1.0
solve(a, 1 - a)    # strongly negative: the structure is inverted
```

## Ghi chú

Mỗi số hạng đều tính được từ trung bình cục bộ của một đại lượng nào đó ($x$, $y$, $x^2$, $y^2$, $x \cdot y$), và mỗi trung bình cục bộ là một bộ lọc hộp (box filter): chỉ cần năm ảnh tích phân (integral image) là xong.
