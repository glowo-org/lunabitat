## Trên giấy là bên trái, trên màn hình là bên phải

Bạn tìm được $d = {{ d }}$. Trên giấy kẻ ô, như vậy $C$ sẽ nằm bên {{ "trái" if paper_side == "left" else "phải" }} khi đi từ $A$ tới $B$. Trên màn hình, $C$ nằm bên **{{ "phải" if side == "right" else "trái" }}**. Diện tích tam giác là ${{ area_abs_tex }}$, nên diện tích có dấu của nó trên màn hình là ${{ signed_area_tex }}$: không phải $\tfrac{d}{2}$, mà là $-\tfrac{d}{2}$.

![Ba điểm ảnh của bạn, vẽ hai lần với cùng các con số. Mũi tên xanh lục cho biết đường đi $A \to B \to C$ vòng theo chiều nào: khi $y$ hướng xuống thì ngược lại.](figure:paper_and_screen)

Lật ngược trục $y$ cũng giống như soi gương: mọi chỗ rẽ trái thành rẽ phải, còn các con số thì giữ nguyên. Vậy với điểm ảnh:

- $d > 0$: $C$ nằm bên **phải** của $A \to B$, và $A$, $B$, $C$ đi vòng **theo chiều kim đồng hồ** trên màn hình;
- $d < 0$: $C$ nằm bên **trái**, và chúng đi vòng **ngược chiều kim đồng hồ**.

Không quy ước nào sai, nhưng bạn phải biết mình đang dùng quy ước nào. *Convex Hull of a Shape* yêu cầu các đỉnh của bao lồi (convex hull) theo thứ tự ngược chiều kim đồng hồ như nhìn thấy trên màn hình, nên ở đó $d < 0$ với mọi bộ ba đỉnh liên tiếp.

## Tiếp theo

Đến giờ, tích có hướng mới chỉ dùng cho các mũi tên, tức là hiệu của hai điểm. Ở checkpoint cuối, nó dùng được cho chính các điểm, và cho cả đường thẳng, khi mỗi thứ được viết bằng ba con số.
