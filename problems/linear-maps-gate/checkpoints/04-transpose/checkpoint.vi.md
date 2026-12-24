---
title: "Chuyển vị: một bảng các điểm"
label_W: "Ma trận $W$ sao cho `P @ W` chứa, theo từng hàng, các điểm của bảng `P` (mỗi hàng một điểm, $x$ bên trái và $y$ bên phải) sau hai bước theo thứ tự $B = {{ B | tex }}$ trước, rồi $A = {{ A | tex }}$: điền từng phần tử như khi bạn viết trên giấy"
---
Với bức ảnh tiếp theo, vẫn hai bước đó chạy theo thứ tự ngược lại: **$B$ trước, rồi $A$**.

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

Lần này các điểm không phải là cột. Đoạn mã lưu chúng trong một bảng `P`, **mỗi hàng một điểm**, $x$ ở cột trái và $y$ ở cột phải. Với bốn góc của mảnh ảnh, bảng đó là

$$
P = {{ table | tex }}
$$

![Mảnh ảnh trên màn hình của bạn, $y$ hướng xuống. Con số ở mỗi góc là số thứ tự hàng của góc đó trong $P$.](figure:the_table)

Đoạn mã di chuyển cả bảng bằng một phép nhân:

```python
P_new = P @ W
```

`@` là phép nhân hai ma trận của numpy. Hàng $i$ của `P_new` phải là điểm ở hàng $i$ của `P` sau cả hai bước, được lưu theo cùng cách như trong `P`.

## Cần nộp

Ma trận $W$, điền từng phần tử như khi bạn viết trên giấy.
