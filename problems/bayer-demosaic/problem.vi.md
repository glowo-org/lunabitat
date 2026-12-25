Cảm biến máy ảnh chỉ đo được một màu ở mỗi điểm ảnh, qua một bộ lọc **Bayer**. **Demosaicing** là điền hai màu còn thiếu ở mọi điểm ảnh; với mỗi màu thiếu, cách song tuyến tính (bilinear) lấy trung bình các điểm ảnh gần nhất đo được màu đó. Cần lấy những điểm lân cận nào thì tuỳ vị trí của điểm ảnh, và ở biên ảnh, một số điểm không tồn tại. Chỉ một công thức là đủ cho mọi trường hợp: lọc các giá trị đo được, lọc cả mặt nạ (mask) cho biết chúng được đo ở đâu, rồi lấy kết quả đầu chia cho kết quả sau. Đó là **tích chập chuẩn hoá (normalized convolution)**.

Ảnh thô từ cảm biến, gọi là ảnh khảm (mosaic), theo mẫu **RGGB**: đỏ ở (hàng chẵn, cột chẵn), xanh dương ở (hàng lẻ, cột lẻ), còn lại là xanh lá.

Với mỗi kênh màu $c$, gọi $\texttt{mask}_c$ là mặt nạ bằng 1 ở nơi cảm biến đo màu $c$ và bằng 0 ở những nơi khác. Với kernel `K = [[1, 2, 1], [2, 4, 2], [1, 2, 1]]`:

$$
\texttt{out}_c = \begin{cases} \dfrac{\operatorname{corr}(\texttt{mosaic} \cdot \texttt{mask}_c,\ K)}{\operatorname{corr}(\texttt{mask}_c,\ K)} & \text{ở nơi } \texttt{mask}_c \text{ bằng } 0 \\[2ex] \texttt{mosaic} & \text{ở nơi } \texttt{mask}_c \text{ bằng } 1 \end{cases}
$$

Ở đây $\operatorname{corr}$ là phép [tương quan chéo (cross-correlation)](concept:convolution-2d) 3×3, coi mọi điểm nằm ngoài ảnh là 0 (zero padding), còn $\cdot$ là phép nhân theo từng điểm ảnh. Tử số là tổng có trọng số của các điểm lân cận đo được màu $c$, mẫu số là tổng các trọng số của chúng.

![Hai điểm ảnh đỏ ở giữa cửa sổ $A$ và $B$ thiếu màu xanh lá. Chỉ tính những trọng số rơi vào điểm ảnh đo được xanh lá: tổng của chúng là 8 ở $A$, và là 4 ở $B$, nằm ở góc ảnh.](figure:missing_green)

## Nhiệm vụ

```python
def solve(mosaic: np.ndarray) -> np.ndarray
```

- `mosaic` có kích thước `(H, W)`, giá trị trong $[0, 1]$, $H$ và $W$ chẵn, $2 \le H, W \le 2048$.
- Trả về một ảnh RGB kích thước `(H, W, 3)`.

## Ví dụ

```python
mosaic = np.array([[0.8, 0.5], [0.5, 0.2]])
solve(mosaic)[0, 0]   # [0.8, 0.5, 0.2]: red measured, green and blue from neighbours
```

## Ghi chú

Nhờ chia cho $\operatorname{corr}(\texttt{mask}_c, K)$, công thức vẫn đúng ở biên ảnh: gần mép có ít điểm lân cận hơn, và các trọng số tự được chuẩn hoá lại. Nếu ở cửa sổ $B$ cũng chia cho 8, màu xanh lá chỉ còn sáng bằng một nửa mức đúng.
