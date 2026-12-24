---
title: "Định thức: phép biến dạng và một diện tích"
label_area: "Diện tích có dấu của hình bình hành mà $G = {{ G | tex }}$ tạo ra từ hộp có các đỉnh $({{ box[0] | join(', ') }})$, $({{ box[1] | join(', ') }})$, $({{ box[2] | join(', ') }})$, $({{ box[3] | join(', ') }})$, các đỉnh lấy theo đúng thứ tự này: dương khi chúng quay cùng chiều với $(0, 0)$, $(1, 0)$, $(0, 1)$"
label_factor: "Số mà mọi diện tích có dấu được nhân với, khi sau phép biến dạng $G$, ảnh đầu ra được co giãn theo hệ số ${{ zoom_tex }}$"
---
Phép biến dạng của checkpoint 1, giờ có đủ cả hai hàng:

$$
G = {{ G | tex }}
$$

Một bộ phát hiện vật thể (detector) đã vẽ một hộp trên ảnh nguồn. Nó liệt kê các đỉnh của hộp theo thứ tự này:

$$
({{ box[0] | join(", ") }}) \qquad ({{ box[1] | join(", ") }}) \qquad ({{ box[2] | join(", ") }}) \qquad ({{ box[3] | join(", ") }})
$$

![Hộp, với các đỉnh được đánh số theo thứ tự của danh sách. Các mũi tên đi quanh hộp theo thứ tự đó.](figure:your_box)

Phép biến dạng đưa bốn đỉnh này tới bốn đỉnh của một hình bình hành trong ảnh đầu ra, vẫn theo thứ tự đó. Sau đó, để xem trước, ảnh đầu ra được co giãn theo hệ số ${{ zoom_tex }}$: mọi toạ độ của mọi điểm trong ảnh đầu ra đều được nhân với ${{ zoom_tex }}$.

**Diện tích có dấu** (signed area) của một đa giác là diện tích của nó kèm theo một dấu, và dấu này do thứ tự các đỉnh quyết định. Nó **dương** khi các đỉnh quay cùng chiều với $(0, 0)$, $(1, 0)$, $(0, 1)$, và **âm** khi chúng quay theo chiều ngược lại.

## Cần nộp

- Diện tích có dấu của hình bình hành trước khi co giãn, với các đỉnh theo thứ tự của danh sách.
- Hai bước gộp lại, phép biến dạng rồi phép co giãn, nhân mọi diện tích có dấu với một số. Hãy cho biết số đó.
