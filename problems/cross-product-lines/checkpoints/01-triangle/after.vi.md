## Một phép tính, hai đáp số

Với thứ tự ${{ order | join(', ') }}$, bạn đã nhân có hướng hai cạnh xuất phát từ ${{ order[0] }}$:

$$
({{ order[1] }} - {{ order[0] }}) \times ({{ order[2] }} - {{ order[0] }}) = {{ e1 | tex }} \times {{ e2 | tex }} = {{ cross | tex }}
$$

Độ dài của nó là ${{ norm_tex }}$. Đó là diện tích hình bình hành tạo bởi hai cạnh, và tam giác của bạn là một nửa của nó: ${{ area_tex }}$. Chia chính vectơ đó cho độ dài của nó, bạn được $n$. Một phép tính cho cả hai đáp số: độ dài cho diện tích, hướng cho vectơ pháp tuyến.

![Hình bình hành của hai cạnh (nét đứt), tam giác của bạn là một nửa của nó, và vectơ pháp tuyến $n$ (vẽ dài hơn 1), đặt ở giữa tam giác.](figure:normal_and_area)

Ba điều cần nhớ.

- **Một nửa.** Độ dài của tích có hướng là diện tích hình bình hành. Với tam giác, bạn phải tự lấy một nửa. Đây là bước dễ quên nhất của bài.
- **Thứ tự chính là hướng.** Bắt đầu từ một đỉnh khác nhưng đi vòng cùng chiều (${{ same_orders[0] }}$ hoặc ${{ same_orders[1] }}$), bạn được cùng $n$. Đi vòng theo chiều kia (${{ flipped_order }}$), bạn được $-n$: vẫn tam giác đó, nhìn từ phía sau. Diện tích như nhau với mọi thứ tự; thứ tự chỉ quyết định bạn nhận vectơ pháp tuyến nào trong hai.
- **Thành phần giữa.** Một cách tính tích có hướng hay gặp là che từng hàng một và lấy mẫu $2 \times 2$ của hai hàng còn lại. Với thành phần giữa, mẫu đó cho $a_1 b_3 - a_3 b_1$: đúng con số nhưng sai dấu. Thành phần giữa cần thêm dấu trừ phía trước. Độ dài không đổi, nên diện tích vẫn đúng, nhưng hướng thì sai. Chỉ phép kiểm tra bằng tích vô hướng mới phát hiện ra.

## Trình kết xuất làm gì với vectơ pháp tuyến

**Loại bỏ mặt sau** (back-face culling). Các tam giác của một bề mặt kín được sắp thứ tự sao cho mọi vectơ pháp tuyến đều chỉ ra ngoài. Một camera đặt tại điểm $E$ chỉ thấy mặt ngoài của một tam giác khi $n$ chỉ về phía camera:

$$
n \cdot (E - A) > 0
$$

Đỉnh nào của tam giác cũng có thể thay cho $A$. Khi con số này âm, tam giác nằm ở phía xa của vật thể, bị phía gần che khuất, nên trình kết xuất (renderer) bỏ qua nó. Chỉ một tích vô hướng cho mỗi tam giác, và khoảng một nửa số tam giác bị loại.

Hãy thử với tam giác của bạn, đặt camera tại gốc toạ độ $O$. $n$ là một bội dương của $({{ cross | join(', ') }})$, nên $n \cdot (O - A)$ cùng dấu với $-({{ cross | join(', ') }}) \cdot ({{ A | join(', ') }}) = {{ facing }}$. Với thứ tự đỉnh ${{ order | join(', ') }}$, camera này thấy **{{ "mặt trước" if face == "front" else "mặt sau" }}** của tam giác{{ "" if face == "front" else ", và một trình kết xuất có loại bỏ mặt sau sẽ không vẽ nó" }}.

![Camera tại $O$, tam giác của bạn, vectơ pháp tuyến $n$ tại $A$, và mũi tên $O - A$ từ $A$ tới camera (nét đứt). {% if face == "front" %}Hai mũi tên chỉ về cùng một phía của tam giác: camera thấy mặt trước.{% else %}Hai mũi tên chỉ về hai phía khác nhau của tam giác: camera thấy mặt sau.{% endif %}{% if near_plane %} Ở đây $O$ nằm gần như trong mặt phẳng của tam giác, nên mũi tên nét đứt gần như chạy dọc theo nó, và camera nhìn tam giác gần như từ cạnh bên.{% endif %}](figure:camera)

**Tô bóng** (shading). Một bề mặt mờ (không bóng loáng) sáng bằng $n \cdot \ell$, trong đó $\ell$ là vectơ đơn vị hướng về nguồn sáng. Tích vô hướng đó là cosin của góc giữa hai vectơ. Vì thế $n$ phải có độ dài 1.

**Vectơ pháp tuyến từ độ sâu.** Một camera độ sâu (depth camera) cho một điểm 3D tại mỗi điểm ảnh. Nhân có hướng bước sang điểm ảnh bên phải với bước xuống điểm ảnh bên dưới, bạn được vectơ pháp tuyến của bề mặt tại điểm ảnh đó. Làm vậy ở mọi điểm ảnh, bản đồ độ sâu (depth map) trở thành bản đồ pháp tuyến (normal map).

## Tiếp theo

Một bức ảnh thì phẳng: nó có hai trục, còn tích có hướng cần ba. Thêm cho mỗi vectơ một thành phần thứ ba bằng 0, và nó vẫn hoạt động. Khi đó nó cho bạn biết một điểm ảnh nằm ở phía nào của một đường thẳng.
