## Tìm toạ độ mà không phải giải

**Trong một cơ sở trực chuẩn, mỗi toạ độ là tích vô hướng với vectơ cơ sở của nó.** Để thấy vì sao, hãy lấy tích vô hướng của $x = c_1 h_1 + c_2 h_2 + c_3 h_3 + c_4 h_4$ với $h_2$. Ba số hạng biến mất, vì $h_2$ vuông góc với các mẫu kia, còn $h_2 \cdot h_2 = 1$. Thứ còn lại là $h_2 \cdot x = c_2$. Với mảnh ảnh của bạn:

$$
\begin{aligned} c_1 &= {{ k4.work[0] }} \\ c_2 &= {{ k4.work[1] }} \\ c_3 &= {{ k4.work[2] }} \\ c_4 &= {{ k4.work[3] }} \end{aligned}
$$

![Mảnh ảnh của bạn là tổng của bốn mẫu, cộng theo từng điểm ảnh.](figure:your_recipe)

Đây lại là ma trận chuyển vị (transpose). Đặt các mẫu làm các cột của một ma trận $H$, thì tổng này là $x = Hc$, còn bốn tích vô hướng là $c = H^\top x$.

Lỗi hay gặp là bỏ quên thừa số $\tfrac12$. Các mẫu gồm $1$ và $-1$ vẫn vuông góc với nhau, nhưng chúng có độ dài 2, nên mọi toạ độ đều ra gấp đôi.

## Bỏ một toạ độ thì mất bao nhiêu

Bạn đã giữ $c_1 = {{ k4.kept[0] }}$ và $c_{{ k4.keep }} = {{ k4.kept[1] }}$, hai toạ độ có độ lớn lớn nhất:

$$
{{ k4.built_combo }} = {{ k4.built | tex }}
$$

![Mảnh ảnh dựng từ hai toạ độ, cộng với phần bỏ đi, thì được mảnh ảnh của bạn.](figure:kept_and_left_out)

Phần bỏ đi là ${{ k4.rest_combo }}$. Hãy tính bình phương độ dài của nó từ bốn điểm ảnh, rồi từ hai toạ độ:

$$
\begin{aligned} & {{ k4.rest_work }} \\ & {{ k4.e2_work }} \end{aligned}
$$

Hai kết quả bằng nhau, và căn bậc hai của số đó là phần mất đi: ${{ k4.error_shown }}{% if not k4.error_whole %} \approx {{ k4.error_dec }}{% endif %}$. Đây là định lý Pythagoras: các mẫu vuông góc với nhau và có độ dài 1, nên bình phương của các toạ độ cộng lại đúng bằng bình phương độ dài.

Vậy chính các toạ độ cho biết bỏ chúng đi thì mất bao nhiêu, và bỏ những toạ độ nhỏ nhất là mất ít nhất. JPEG làm cho một bức ảnh nhẹ đi theo cách đó.

*Six Numbers, One Rotation* bắt đầu từ những vectơ không trực chuẩn, và tạo ra từ chúng một cơ sở trực chuẩn.
