---
title: Một mặt phẳng qua nhiều mẫu hơn mức cần
label_plane: "Mặt phẳng bình phương tối thiểu $d = u\,x + v\,y + h$ qua {{ count_word }} mẫu của bạn: $u$ ở ô trên cùng, $v$ ở ô giữa, $h$ ở ô dưới cùng"
label_d: "Độ lệch mà mặt phẳng này cho điểm ảnh $Q = ({{ Q | join(', ') }})$"
---
Một camera stereo gắn trên ô tô nhìn mặt đường. Hai ống kính của nó thấy mỗi điểm của cảnh ở hai vị trí hơi khác nhau, và khoảng dịch giữa hai vị trí đó, tính bằng điểm ảnh, là **độ lệch (disparity)** $d$ của điểm ảnh ấy. Trên một mặt đường phẳng, độ lệch tuân theo một mặt phẳng, như trong bài *None, One or a Line of Them*:

$$
d = u\,x + v\,y + h
$$

Ba mẫu không thẳng hàng là đủ để xác định chính xác một mặt phẳng như vậy. Nhưng một bộ so khớp (matcher) thật trả về nhiều mẫu hơn hẳn, mẫu nào cũng có chút nhiễu, và không mặt phẳng nào đi qua tất cả. Đây là {{ count_word }} mẫu của bạn:

{% for q in pix -%}
- điểm ảnh $({{ q[0] }}, {{ q[1] }})$ có độ lệch ${{ dis[loop.index0] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![{{ count_word | capitalize }} mẫu của bạn trong ảnh, $y$ hướng xuống. Số cạnh mỗi mẫu là độ lệch của nó. Tại điểm ảnh $Q$, bộ so khớp không tìm được gì.](figure:disparity_samples)

Phương pháp vẫn như trước, chỉ thêm một cột. Với các ẩn theo thứ tự $(u, v, h)$, hàng $i$ của $A$ là $(x_i, y_i, 1)$, và $b$ chứa các độ lệch. Bây giờ $A^\top A\,w = A^\top b$ là ba phương trình cho ba ẩn.

## Cần nộp

- Mặt phẳng bình phương tối thiểu (least squares) qua các mẫu của bạn: $u$ ở ô trên cùng, $v$ ở ô giữa, $h$ ở ô dưới cùng.
- Độ lệch mà mặt phẳng này cho điểm ảnh $Q = ({{ Q | join(', ') }})$: một số.

## Ghi chú

Hãy bắt đầu từ phương trình thứ ba, phương trình đến từ cột số 1. Dùng nó để khử $h$ khỏi hai phương trình kia, và các số của bạn sẽ không bị lớn lên.
