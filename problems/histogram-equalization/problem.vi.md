Ảnh tối hoặc ảnh bạc màu có các mức xám dồn vào một khoảng hẹp. Phép **cân bằng biểu đồ tần suất (histogram equalization)** trải chúng ra cả dải 0–255 nhờ hàm phân phối tích luỹ (CDF): vị trí mới của mỗi mức xám được quyết định bởi tỉ lệ điểm ảnh có giá trị bằng hoặc thấp hơn mức đó. Vì vậy, những mức có nhiều điểm ảnh được đẩy ra xa nhau, còn những mức không có điểm ảnh nào thì không chiếm chỗ.

![Cùng một bức ảnh tối, trước và sau khi cân bằng, kèm biểu đồ tần suất (histogram, các cột) và CDF (màu tím). Đoạn dốc đứng trên vài mức xám trở thành một đường lên gần như đều từ 0 đến 255.](figure:night_scene)

Với một ảnh `uint8` có $N$ điểm ảnh:

1. Trong [biểu đồ tần suất](concept:histograms-and-tone-curves), $\mathrm{hist}[v]$ là số điểm ảnh có giá trị $v$; $\mathrm{cdf}[v] = \mathrm{hist}[0] + \dots + \mathrm{hist}[v]$.
2. $\mathrm{cdf}_\text{min}$ là giá trị **nhỏ nhất khác 0** của $\mathrm{cdf}$. Trừ đi giá trị này thì mức tối nhất của ảnh thành 0.
3. Mỗi điểm ảnh $v$ trở thành $\operatorname{round}\!\left(\frac{\mathrm{cdf}[v] - \mathrm{cdf}_\text{min}}{N - \mathrm{cdf}_\text{min}} \cdot 255\right)$, trong đó $\operatorname{round}(x)$ là $\lfloor x + 0.5 \rfloor$, không phải `np.round`.
4. Nếu mọi điểm ảnh đều bằng nhau ($N = \mathrm{cdf}_\text{min}$), trả về ảnh giữ nguyên.

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Trả về một mảng `uint8` kích thước `(H, W)`; mọi điểm ảnh phải khớp chính xác.

## Ví dụ

```python
image = np.array([[52, 55], [61, 52]], np.uint8)
solve(image)  # [[0, 128], [255, 0]]
```

## Ghi chú

Hãy lập một bảng tra (lookup table) 256 phần tử một lần rồi áp dụng cho cả ảnh bằng `lut[image]`, thay vì xử lý từng điểm ảnh.
