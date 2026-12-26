---
title: Đường cong dưới dạng bảng
label_slope: "Độ dốc của đường cong tại mức xám {{ v[2] }}, lấy giữa hai mức xám {{ v[1] }} và {{ v[3] }}"
label_out: "Chênh lệch trên màn hình giữa hai mức xám gần {{ v[2] }} mà trong ảnh gốc chênh nhau {{ d }}"
label_din: "Chênh lệch trong ảnh gốc giữa hai mức xám gần {{ v[2] }} mà trên màn hình chênh nhau {{ D }}"
---
Trình chỉnh sửa ảnh lưu đường cong tông màu (tone curve) dưới dạng một bảng. Với mỗi mức xám của ảnh gốc, từ 0 (đen) đến 255 (trắng), bảng ghi mức xám trên màn hình. Đây là năm cột trong bảng của bạn, cách nhau {{ s }} mức xám:

$$
\begin{array}{r|ccccc} \text{mức xám trong ảnh gốc} & {{ v | join(' & ') }} \\ \hline \text{mức xám trên màn hình} & {{ T | join(' & ') }} \end{array}
$$

![Năm cột trong bảng của bạn, mỗi cột một điểm. Một đường cong trùng với đường nét đứt thì không thay đổi gì.](figure:your_table)

Đường cong của bạn biến mức xám {{ v[2] }} thành {{ T[2] }}. Giờ hãy sang một mức xám sáng hơn {{ v[2] }} một chút. Màn hình cũng sáng lên, nhưng với một lượng khác. **Độ dốc (slope)** của đường cong cho biết lượng đó: nó là thay đổi trên màn hình khi mức xám trong ảnh gốc tăng thêm 1.

Hãy lấy độ dốc tại {{ v[2] }} từ hai cột ở hai bên nó, cột của {{ v[1] }} và cột của {{ v[3] }}. Giữa hai cột này, hãy coi đường cong là một đường thẳng.

## Hai đốm cạnh nhau

Hai đốm của bức ảnh chạm vào nhau, và mức xám của chúng gần {{ v[2] }}, đều nằm giữa {{ v[1] }} và {{ v[3] }}. Trong ảnh gốc, chúng chênh nhau {{ d }}.

## Cần nộp

- Độ dốc của đường cong tại {{ v[2] }}.
- Hai đốm chênh nhau bao nhiêu trên màn hình.
- Trong ảnh gốc, hai mức xám gần {{ v[2] }} phải chênh nhau bao nhiêu để trên màn hình chúng chênh nhau {{ D }}.

Dùng độ dốc chính xác cho cả ba, đừng dùng số đã làm tròn.
