## Bên trái trên giấy, bên phải trên màn hình

Bạn tìm được $d = {{ d }}$. Trên giấy kẻ ô, điều đó sẽ đặt $C$ ở bên {{ "trái" if paper_side == "left" else "phải" }} của đường đi từ $A$ tới $B$. Trên màn hình, $C$ nằm ở bên **{{ "phải" if side == "right" else "trái" }}**. Diện tích tam giác là ${{ area_abs_tex }}$, nên diện tích có dấu của nó trên màn hình là ${{ signed_area_tex }}$: không phải $\tfrac{d}{2}$, mà là $-\tfrac{d}{2}$.

![Ba điểm ảnh của bạn, vẽ hai lần với cùng các con số. Mũi tên xanh lục cho biết đường đi $A \to B \to C$ vòng theo chiều nào: chiều ngược lại khi $y$ hướng xuống.](figure:paper_and_screen)

Lật ngược trục $y$ là một phép soi gương. Hãy giơ một tờ giấy kẻ ô trước gương: mọi lần rẽ trái trên đó thành rẽ phải, và mọi đường đi ngược chiều kim đồng hồ thành theo chiều kim đồng hồ, nhưng các con số viết trên đó vẫn giữ nguyên. Vậy với các điểm ảnh:

- $d > 0$: $C$ nằm bên **phải** của $A \to B$, và $A$, $B$, $C$ đi vòng **theo chiều kim đồng hồ** trên màn hình;
- $d < 0$: $C$ nằm bên **trái**, và chúng đi vòng **ngược chiều kim đồng hồ**.

Các điểm của bạn đi vòng {{ "theo chiều kim đồng hồ" if turn == "clockwise" else "ngược chiều kim đồng hồ" }}.

Checkpoint 1 nói cùng điều này theo cách của nó. Với $x$ hướng sang phải và $y$ hướng xuống, quy tắc bàn tay phải đưa $z$ đi vào trong màn hình, ra xa bạn. Vậy là bạn nhìn mặt phẳng từ phía sau, và nhìn từ phía sau thì tam giác nào cũng cho thấy mặt kia của nó.

Không quy ước nào sai, nhưng bạn phải biết mình đang dùng quy ước nào. Bài *Convex Hull of a Shape* trong kho đề yêu cầu bao lồi (convex hull) đi ngược chiều kim đồng hồ như nhìn trên màn hình, và đó là lý do phép thử trên ba đỉnh liên tiếp của nó là "$< 0$".

Thứ tự các thừa số cũng quan trọng: $(C - A) \times (B - A)$ bằng $-d$, tức phía bên kia. Ở checkpoint 1, đổi thứ tự làm vectơ pháp tuyến quay ngược. Ở đây dấu chính là thứ cho bạn biết phía.

## Phép thử hướng

"$C$ nằm ở phía nào của $A \to B$?" chỉ tốn hai phép nhân và một phép trừ. Với các điểm ảnh toạ độ nguyên, câu trả lời là chính xác: không phép chia, không căn bậc hai, không góc, không có gì phải làm tròn. Vì thế hình học trên ảnh dùng nó ở khắp nơi. Nó được gọi là phép thử hướng (orientation test).

- **Bao lồi.** Duyệt các điểm theo thứ tự đã sắp xếp, và chỉ giữ một điểm khi đường viền vẫn tiếp tục rẽ cùng một chiều. Mỗi quyết định là một phép thử hướng.
- **Một điểm ảnh có nằm trong tam giác không?** Có, khi nó nằm cùng phía với cả ba cạnh: ba phép thử. Đây là cách bộ raster hoá (rasteriser) quyết định một tam giác phủ những điểm ảnh nào.
- **Hai đoạn thẳng có cắt nhau không?** Có, khi hai đầu của mỗi đoạn nằm ở hai phía của đoạn kia: bốn phép thử.
- **Diện tích một đa giác.** Chọn một điểm cố định, và cộng diện tích có dấu của các tam giác mà nó tạo với từng cạnh. Nhờ dấu, mọi phần nằm ngoài đa giác triệt tiêu nhau.

## Tiếp theo

Đến giờ tích có hướng làm việc trên các mũi tên, tức hiệu giữa các điểm. Ở checkpoint cuối, nó làm việc trên chính các điểm, và trên các đường thẳng, khi mỗi thứ được viết bằng ba con số.
