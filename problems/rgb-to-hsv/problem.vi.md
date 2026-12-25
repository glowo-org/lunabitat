RGB trộn lẫn màu với độ sáng: vào bóng râm, cả ba con số đều giảm. **HSV** tách chúng ra: sắc độ (hue) là màu gì, độ bão hoà (saturation) là màu thuần đến đâu, value là sáng đến đâu. Giờ bóng râm chỉ làm đổi value. Vì vậy, muốn chọn ra "mọi thứ màu xanh lá" khi ánh sáng thay đổi, cách thường dùng là đặt ngưỡng trên sắc độ.

![Bên trái là các màu trong phần Ví dụ và thêm một màu xanh lá: góc là sắc độ, khoảng cách tới tâm là độ bão hoà. Bên phải là màu xanh lá đó ở ngoài sáng và trong bóng râm: $R, G, B$ giảm một nửa, $H$ và $S$ giữ nguyên.](figure:light_and_shade)

Với một điểm ảnh có $R, G, B$ trong $[0, 1]$, đặt $\mathrm{mx} = \max(R, G, B)$, $\mathrm{mn} = \min(R, G, B)$, $d = \mathrm{mx} - \mathrm{mn}$:

- $V = \mathrm{mx}$
- $S = d / \mathrm{mx}$, hoặc bằng 0 nếu $\mathrm{mx} = 0$
- $H$ (tính bằng độ, trong $[0, 360)$) bằng 0 nếu $d = 0$; nếu không, xét theo thứ tự $R, G, B$ và lấy kênh đầu tiên bằng $\mathrm{mx}$:
  - $R$: $H = 60 \cdot \left(\frac{G - B}{d} \bmod 6\right)$
  - $G$: $H = 60 \cdot \left(\frac{B - R}{d} + 2\right)$
  - $B$: $H = 60 \cdot \left(\frac{R - G}{d} + 4\right)$

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, các kênh theo thứ tự RGB, giá trị trong $[0, 1]$, $1 \le H, W \le 2048$.
- Trả về một mảng kích thước `(H, W, 3)` với ba kênh $H, S, V$.

## Cách chấm

Độ bão hoà và value được lệch không quá $10^{-6}$ so với đáp án; sắc độ được lệch không quá $10^{-6}$ độ, đo theo vòng tròn (nên 359.9999999 và 0 được coi là bằng nhau).

## Ví dụ

```python
solve(np.array([[[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [0.5, 0.5, 0.5]]]))
# hue 0, 120, 240, 60, 0;  saturation 1, 1, 1, 1, 0;  value 1, 1, 1, 1, 0.5
```

## Ghi chú

Dùng `if` của Python cho từng điểm ảnh thì chậm khi ảnh lớn; numpy có cách [chọn cho mọi điểm ảnh cùng một lúc](concept:vectorized-conditionals).

Với số chia dương, `%` của Python và `np.mod` của numpy luôn cho kết quả không âm, đúng là thứ mà trường hợp R cần. Còn `np.fmod` thì giữ nguyên dấu trừ.
