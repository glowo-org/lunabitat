## Đường về là ma trận chuyển vị

$R$ dẫn từ toạ độ tấm đánh dấu (marker) sang toạ độ máy ảnh. Các cột của nó dài 1 và vuông góc với nhau, nên ${R^\top R} = I$, và ma trận chuyển vị (transpose) $R^\top$ dẫn ngược trở lại. Trong ảnh, hai cạnh nghiêng buộc bạn phải tính ma trận nghịch đảo. Ở đây không phải giải gì cả.

{% if pose.mode == "into" -%}
**Điểm $P$.** Tư thế (pose) quay bằng $R$ trước, rồi cộng $t$. Đi ngược lại thì phải hoàn tác bước cuối cùng trước tiên: trừ $t$ đi, rồi quay ngược lại.

$$
X_m = R^\top (P - t) = R^\top {{ k4.moved | tex }} = {{ k4.point | tex }}
$$

**Máy ảnh.** Toạ độ máy ảnh của chính nó là $(0, 0, 0)$, nên cũng đường về ấy cho ra vị trí $C$ của nó:

$$
C = R^\top (0 - t) = -R^\top t = {{ k4.origin | tex }}
$$

![Vẫn cảnh đó trong toạ độ tấm đánh dấu, với mũi tên nét đứt $C$ tới máy ảnh. Đường xanh lục hạ thẳng từ $P$ xuống mặt phẳng của tờ giấy.](figure:other_side)

Lỗi hay gặp ở đây là lấy $-t$ làm vị trí của máy ảnh. Mũi tên đó đúng là đi từ tấm đánh dấu tới máy ảnh, nhưng các phần tử $({{ k4.minus_v | join(", ") }})$ của nó được đếm dọc theo các trục của máy ảnh. Nhân với $R^\top$, bạn được chính mũi tên ấy đếm dọc theo các trục của tấm đánh dấu.
{%- else -%}
**Điểm $P$.** Tư thế (pose) trừ $C$ trước, rồi quay bằng $R$. Đi ngược lại thì phải hoàn tác bước cuối cùng trước tiên: quay ngược lại, rồi cộng $C$.

$$
X_m = R^\top P + C = {{ k4.turned | tex }} + {{ pose.v | tex }} = {{ k4.point | tex }}
$$

**Đỉnh của tấm đánh dấu.** Toạ độ tấm đánh dấu của nó là $(0, 0, 0)$, và bạn cần toạ độ máy ảnh của nó. Đó đúng là chiều mà tư thế dẫn đi, nên giữ nguyên $R$:

$$
t = R\,(0 - C) = -R\,C = {{ k4.origin | tex }}
$$

![Vẫn cảnh đó trong toạ độ máy ảnh, với mũi tên nét đứt $t$ tới đỉnh $o$ của tấm đánh dấu. Đường xanh lục nối $P$ với mặt phẳng của tờ giấy, vuông góc với mặt phẳng đó.](figure:other_side)

Lỗi hay gặp ở đây là lấy $-C$ làm toạ độ của đỉnh $o$. Mũi tên đó đúng là đi từ máy ảnh tới tấm đánh dấu, nhưng các phần tử $({{ k4.minus_v | join(", ") }})$ của nó được đếm dọc theo các trục của tấm đánh dấu. Nhân với $R$, bạn được chính mũi tên ấy đếm dọc theo các trục của máy ảnh.
{%- endif %}

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Transpose Leads Back*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Bases, change of basis and orthogonality*.

Khối tiếp theo là *Least squares*, bắt đầu với bài *The Line Nobody Is On*. Bạn sẽ gặp lại thừa số $T$ của bài kiểm tra này trong *What a Fit Can Reach*, dưới cái tên thường gặp là $R$: nhờ nó, phép khớp trở thành một hệ phương trình đã có sẵn dạng tam giác.
