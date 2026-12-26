**Homography** là một ma trận $H$ cỡ 3×3, đưa các điểm của một mặt phẳng sang một mặt phẳng khác khi góc nhìn thay đổi: một tờ giấy bị chụp nghiêng, một sân bóng nhìn từ khán đài, hai tấm ảnh ghép thành ảnh toàn cảnh (panorama). Chỉ cần vài cặp điểm khớp (match) là tìm được nó: mỗi cặp cho hai phương trình tuyến tính với chín phần tử của $H$, và bộ phần tử tốt nhất cho tất cả các cặp chính là một vectơ kỳ dị (singular vector).

Trong [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates), $[x', y', w']^\top = H\,[x, y, 1]^\top$, và điểm nhận được là $(x'/w', y'/w')$.

![Bốn cặp điểm khớp, từ ảnh chụp một tờ giấy sang tờ giấy phẳng. Các đường xanh dương song song trên tờ giấy, nhưng chụm lại trong ảnh chụp.](figure:four_matches)

Cho $N \ge 4$ cặp điểm khớp $\texttt{src}[i] \to \texttt{dst}[i]$, hãy ước lượng $H$ bằng **DLT có chuẩn hoá (normalised Direct Linear Transform)**:

1. **Chuẩn hoá (normalise)** `src` và `dst`, mỗi bên riêng (chuẩn hoá Hartley): dời trọng tâm (centroid) của các điểm về gốc toạ độ, rồi co giãn sao cho khoảng cách trung bình từ các điểm tới gốc là $\sqrt{2}$. Nếu để nguyên toạ độ điểm ảnh, các phần tử của ma trận $A$ dưới đây trải từ 1 đến hàng triệu: khi các điểm nằm sát nhau và xa $(0, 0)$, chỉ một chút nhiễu cũng có thể làm $H$ sai rất nhiều.
2. **Xếp chồng (stack)** hai phương trình của mọi cặp thành một ma trận $A$ cỡ $2N \times 9$.
3. **Giải** $A h = 0$ [sát nhất có thể](concept:homogeneous-least-squares): $h$, gồm 9 phần tử của $H$, là vectơ đơn vị làm $\lVert A h \rVert$ nhỏ nhất (vectơ kỳ dị phải ứng với trị kỳ dị nhỏ nhất).

## Nhiệm vụ

```python
def solve(src: np.ndarray, dst: np.ndarray) -> np.ndarray
```

- `src`, `dst` có kích thước `(N, 2)`, $4 \le N \le 500$, toạ độ lớn nhất cỡ vài nghìn điểm ảnh. Ở một số test, `dst` có thêm nhiễu nhỏ. Trong bốn điểm đầu tiên, không có ba điểm nào thẳng hàng.
- Trả về một mảng kích thước `(3, 3)`, được nhân với một hệ số sao cho `H[2, 2] = 1`.

## Cách chấm

$H$ của bạn được chấp nhận nếu sai số chiếu lại (reprojection RMSE) trên các cặp điểm khớp đã cho, $\sqrt{\operatorname{mean} \lVert \operatorname{project}(H, \texttt{src}) - \texttt{dst} \rVert^2}$, không vượt quá $1.01 \times$ sai số của lời giải mẫu cộng $10^{-6}$ điểm ảnh, và `H[2, 2] = 1` với sai lệch không quá $10^{-6}$.

## Ví dụ

```python
src = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
dst = np.array([[0, 0], [2, 0], [2, 2], [0, 2]], float)
solve(src, dst)  # [[2, 0, 0], [0, 2, 0], [0, 0, 1]]
```

## Ghi chú

- $h$ ở bước 3 là của các điểm đã chuẩn hoá. Vậy $H$ nào dùng được cho các điểm ban đầu?
- Phép biến đổi affine (6 tham số) không biểu diễn được phối cảnh (perspective): các đường song song vẫn song song. Những phần tử nào của $H$ làm các đường thẳng chụm lại?
