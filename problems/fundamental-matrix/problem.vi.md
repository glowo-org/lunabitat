Chụp hai tấm ảnh của cùng một cảnh từ hai vị trí khác nhau. Từ một điểm $x$ của ảnh thứ nhất, bạn chưa biết nó nằm ở đâu trong ảnh thứ hai (điều đó tuỳ vào độ sâu của nó), nhưng biết chắc nó nằm trên một đường thẳng của ảnh đó: **đường epipolar (epipolar line)** của $x$. Chỉ một ma trận 3×3, **ma trận cơ bản (fundamental matrix)** $F$, chứa quan hệ này cho mọi điểm cùng lúc, và tám cặp điểm khớp (match) là đủ để tìm ra nó. Không cần biết gì về hai máy ảnh. Ảnh stereo, dựng cảnh 3D từ nhiều ảnh (structure from motion) và việc loại các cặp khớp sai đều bắt đầu từ $F$.

![Ba góc của một ngôi nhà trong ảnh 1, và các đường epipolar của chúng trong ảnh 2. Mỗi điểm khớp nằm trên đường cùng màu với nó, và mọi đường cùng đi qua một điểm, epipole $e'$.](figure:three_lines)

Với mọi cặp điểm khớp $x \leftrightarrow x'$, viết theo [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates) $[x, y, 1]^\top$, tính bằng điểm ảnh,

$$
x'^\top F x = 0
$$

- $F x$ là đường epipolar của $x$ trong ảnh 2: bộ ba $(a, b, c)$ chỉ đường thẳng $a \cdot x + b \cdot y + c = 0$, và $x'$ nằm trên đường này. $F^\top x'$ là đường epipolar của $x'$ trong ảnh 1.
- Mọi đường epipolar của ảnh 2 cùng đi qua một điểm, gọi là **epipole** $e'$ (chỗ máy ảnh 1 sẽ hiện ra trong ảnh 2). Vậy $e'^\top F x = 0$ với mọi $x$, tức là $e'^\top F = 0$: $F$ suy biến (singular), có **hạng (rank) 2**. Ảnh 1 cũng có epipole riêng.
- $F$ không có tỉ lệ cố định: mọi bội khác 0 của nó đều mô tả cùng một quan hệ hình học.

**Thuật toán 8 điểm có chuẩn hoá (normalised 8-point algorithm)** ước lượng $F$ từ $N \ge 8$ cặp điểm khớp:

1. **Chuẩn hoá (normalise)** các điểm của mỗi ảnh, mỗi ảnh riêng: $T$ dời trọng tâm (centroid) của `pts1` về gốc toạ độ, rồi co giãn sao cho khoảng cách trung bình từ các điểm tới gốc là $\sqrt{2}$; $T'$ làm như vậy với `pts2`. Từ đây dùng $\hat{x} = T x$ và $\hat{x}' = T' x'$.
2. **Giải hệ tuyến tính.** Mỗi cặp điểm khớp cho một phương trình tuyến tính $\hat{x}'^\top \hat{F} \hat{x} = 0$ với 9 phần tử của $\hat{F}$. Xếp chồng chúng thành một ma trận $A$ cỡ $N \times 9$ và lấy [vectơ đơn vị $f$ làm $\lVert A f \rVert$ nhỏ nhất](concept:homogeneous-least-squares): vectơ kỳ dị phải (right singular vector) ứng với trị kỳ dị nhỏ nhất.
3. **Ép về hạng 2.** Khi có nhiễu, $\hat{F}$ vừa tìm được có hạng 3, và các đường epipolar của nó không còn cùng đi qua một điểm. Hãy thay nó bằng [ma trận hạng 2 gần nó nhất](concept:low-rank-approximation): trong [phân tích SVD](concept:svd) $\hat{F} = U \operatorname{diag}(\sigma_1, \sigma_2, \sigma_3) V^\top$, đặt $\sigma_3 = 0$.
4. **Khử chuẩn hoá (denormalise)**, để kết quả dùng được với toạ độ điểm ảnh ban đầu.

## Nhiệm vụ

```python
def solve(pts1: np.ndarray, pts2: np.ndarray) -> np.ndarray
```

- `pts1`, `pts2` có kích thước `(N, 2)`, $8 \le N \le 500$: `pts1[i] = (x, y)` trong ảnh 1 khớp với `pts2[i]` trong ảnh 2. Toạ độ tính bằng điểm ảnh, từ khoảng 0 đến 4000.
- Các cặp điểm khớp đến từ hai máy ảnh lỗ kim (pinhole) đặt ở hai vị trí khác nhau, nội tham số (intrinsics) có thể khác nhau, cùng nhìn một cảnh không phẳng, nên $F$ tồn tại và là duy nhất, sai khác một hệ số tỉ lệ. Ở một số test, cả hai ảnh có thêm nhiễu với độ lệch chuẩn (standard deviation) tối đa 2 điểm ảnh. Không có cặp khớp sai nào.
- Trả về $F$ là một mảng float64 kích thước `(3, 3)`, với tỉ lệ bất kỳ khác 0, trong đó ảnh 1 đứng bên phải: $x'^\top F x = 0$ với $x$ lấy từ `pts1` và $x'$ lấy từ `pts2`.

## Cách chấm

Các phần tử của $F$ không được so sánh trực tiếp, vì tỉ lệ của nó là tuỳ ý. $F$ của bạn được chấp nhận nếu thoả mãn cả hai điều kiện:

- **Hạng 2.** Đưa $F$ của bạn về lại toạ độ chuẩn hoá của bước 1, $\hat{F} = T'^{-\top} F T^{-1}$. Các trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \sigma_3$ của nó phải thoả mãn $\sigma_3 \le 10^{-9} \cdot \sigma_1$. (Trong toạ độ điểm ảnh, các phần tử của $F$ chênh nhau nhiều bậc độ lớn, nên các trị kỳ dị của nó cũng vậy, dù hạng là bao nhiêu.)
- **Khoảng cách epipolar.** Với một cặp điểm khớp $x \leftrightarrow x'$, đặt $l' = F x$, $l = F^\top x'$ và

  $$
  d = \tfrac{1}{2} \cdot \left( \frac{|x'^\top F x|}{\sqrt{{l'_1}^2 + {l'_2}^2}} + \frac{|x'^\top F x|}{\sqrt{l_1^2 + l_2^2}} \right)
  $$

  là trung bình của hai khoảng cách, tính bằng điểm ảnh: từ $x'$ và từ $x$, mỗi điểm tới đường epipolar của nó. Trung bình của $d$ trên các cặp điểm khớp đã cho không được vượt quá $1.1 \times$ giá trị đó của lời giải mẫu cộng $10^{-6}$ điểm ảnh.

Lời giải mẫu làm đúng theo bốn bước trên. Khi có ít cặp điểm và có nhiễu, kết quả phụ thuộc vào những chi tiết như cách chuẩn hoá; hệ số 1.1× đủ rộng cho một cách chuẩn hoá hợp lý khác, nhưng không đủ cho một bước bị bỏ qua hay đặt sai chỗ.

## Ví dụ

```python
pts1 = np.array([[2, 1], [6, 1], [9, 2], [4, 4], [8, 5], [1, 6], [5, 7], [9, 8]], float)
pts2 = np.array([[1, 1], [3, 1], [7, 2], [0, 4], [7, 5], [-1, 6], [2, 7], [8, 8]], float)
solve(pts1, pts2)  # a multiple of [[0, 0, 0], [0, 0, 1], [0, -1, 0]]
```

Mọi điểm giữ nguyên hàng và chỉ dịch ngang: đây là một cặp ảnh stereo đã được nắn thẳng hàng (rectified). Đúng vậy, $x'^\top F x = y' - y$, và đường epipolar của $(x, y)$ là $F x = (0, 1, -y)$, tức hàng $y' = y$. Các đường này song song với nhau: epipole nằm ở vô cực.

## Ghi chú

- Cách khử chuẩn hoá ở đây không giống với homography. Hãy thay $\hat{x} = T x$ và $\hat{x}' = T' x'$ vào $\hat{x}'^\top \hat{F} \hat{x} = 0$ rồi xem giữa $x'^\top$ và $x$ là gì.
- Trong ví dụ, `F[2, 2] = 0`, nên không thể cố định phần tử đó bằng 1 thay cho việc cố định độ dài của $f$.
- Khi có đúng 8 cặp điểm khớp, $A$ có cỡ $8 \times 9$: hãy chắc chắn rằng vectơ bạn lấy đúng là vectơ null của nó.
