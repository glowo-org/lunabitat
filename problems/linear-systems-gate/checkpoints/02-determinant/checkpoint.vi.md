---
title: "Định thức: phép biến dạng và một diện tích"
label_area: "Diện tích có dấu của hình bình hành mà $G = {{ G | tex }}$ tạo ra từ hộp có các góc $({{ box[0] | join(', ') }})$, $({{ box[1] | join(', ') }})$, $({{ box[2] | join(', ') }})$, $({{ box[3] | join(', ') }})$, các góc lấy theo đúng thứ tự này: dương khi chúng quay cùng chiều với $(0, 0)$, $(1, 0)$, $(0, 1)$"
label_factor: "Số mà mọi diện tích có dấu được nhân lên khi sau phép biến dạng $G$ là một phép co giãn ảnh đầu ra theo hệ số ${{ zoom_tex }}$"
---
Phép biến dạng của checkpoint 1, với cả hai hàng:

$$
G = {{ G | tex }}
$$

Nó đưa điểm $z = (x, y)$ của ảnh nguồn tới $A z + t$ trong ảnh đầu ra: $A$ là hai cột đầu của $G$, còn $t$ là cột cuối.

## Diện tích có dấu

Diện tích của một đa giác nhận một dấu từ thứ tự liệt kê các góc của nó. Nó **dương** khi các góc quay cùng chiều với $(0, 0)$, $(1, 0)$, $(0, 1)$, và **âm** khi chúng quay theo chiều ngược lại. Quy tắc này không phụ thuộc vào việc trục $y$ được vẽ hướng nào.

## Một hộp

Một bộ phát hiện (detector) đã vẽ một hộp trên ảnh nguồn. Nó liệt kê các góc theo thứ tự này:

$$
({{ box[0] | join(", ") }}) \qquad ({{ box[1] | join(", ") }}) \qquad ({{ box[2] | join(", ") }}) \qquad ({{ box[3] | join(", ") }})
$$

![Hộp, các góc được đánh số theo thứ tự của danh sách. Các mũi tên đi vòng quanh nó theo thứ tự đó.](figure:your_box)

Phép biến dạng đưa bốn góc tới bốn góc của một hình bình hành trong ảnh đầu ra, theo cùng thứ tự.

## Một bản xem trước

Để xem trước, ảnh đầu ra sau đó được co giãn theo hệ số ${{ zoom_tex }}$: mọi toạ độ của mọi điểm đầu ra được nhân với ${{ zoom_tex }}$.

## Nộp gì

- Diện tích có dấu của hình bình hành, các góc theo thứ tự của danh sách.
- Số mà hai bước gộp lại, phép biến dạng rồi phép co giãn, nhân vào mọi diện tích có dấu.
