## Một phép tính, hai đáp số

Với thứ tự ${{ order | join(', ') }}$, bạn đã lấy tích có hướng của hai cạnh xuất phát từ ${{ order[0] }}$:

$$
({{ order[1] }} - {{ order[0] }}) \times ({{ order[2] }} - {{ order[0] }}) = {{ e1 | tex }} \times {{ e2 | tex }} = {{ cross | tex }}
$$

**Hướng** của nó cho vectơ pháp tuyến: chia vectơ này cho độ dài của nó, ${{ norm_tex }}$, là bạn có $n$. **Độ dài** của nó là diện tích hình bình hành của hai cạnh. Tam giác chỉ là một nửa hình đó, ${{ area_tex }}$, và rất dễ quên chia đôi.

![Hình bình hành của hai cạnh (nét đứt), tam giác của bạn là một nửa của nó, và vectơ pháp tuyến $n$ (vẽ dài hơn 1). Bạn đang nhìn từ phía mà $n$ chỉ tới.](figure:normal_and_area)

## Thứ tự quyết định mặt nào

Bắt đầu từ một đỉnh khác nhưng vẫn đi vòng theo chiều cũ (${{ same_orders[0] }}$ hoặc ${{ same_orders[1] }}$), bạn vẫn được $n$. Đi vòng theo chiều ngược lại (${{ flipped_order }}$), bạn được $-n$: vẫn tam giác ấy, vẫn diện tích ấy, nhưng nhìn từ phía sau. Nhìn từ phía mà $n$ chỉ tới, các đỉnh đi vòng ngược chiều kim đồng hồ.

Trình kết xuất (renderer) dựa vào điều này. Các tam giác của một bề mặt kín được xếp thứ tự đỉnh sao cho mọi vectơ pháp tuyến đều chỉ ra ngoài, và trình kết xuất bỏ qua tam giác nào có vectơ pháp tuyến hướng ra xa camera: tam giác đó nằm ở phía khuất của vật.

## Tiếp theo

Ảnh thì phẳng: nó chỉ có hai trục, còn tích có hướng cần ba. Thêm cho mỗi vectơ một thành phần thứ ba bằng 0, bạn vẫn tính được. Khi đó nó cho biết một điểm ảnh nằm bên nào của một đường thẳng.
