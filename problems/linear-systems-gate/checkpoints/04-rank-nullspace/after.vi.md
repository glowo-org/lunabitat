## Kết quả cho thấy gì

{% set s = show.second -%}
{% if case == "landings" -%}
Hãy nhìn $H$ trước. Hàng 2 bằng ${{ s.ratio }}$ lần hàng 1, nên $H$ có hạng (rank) 1, và cả hai cột của nó đều là bội của $({{ s.u | join(", ") }})$. Việc $H$ làm với một điểm $(x, y)$ chỉ phụ thuộc vào một con số, ${{ s.form }}$. $P$ có được chạm tới hay không là do cột thứ ba của $M$ quyết định.

{% if s.rank == 1 -%}
Ở đây cột đó là $h - P = ({{ s.last | join(", ") }})$, cũng là một bội của $({{ s.u | join(", ") }})$ như hai cột kia. Vì vậy hàng 2 của $M$ vẫn bằng ${{ s.ratio }}$ lần hàng 1, phép khử chỉ để lại một phần tử trụ, và $M$ có **hạng 1**. Có hai ẩn tự do, nên một cơ sở của không gian null có **hai** vectơ: số cột trừ đi hạng, $3 - 1$. Một cách chọn:

$$
({{ s.kernel[0] | join(", ") }}) \qquad \left({{ s.kernel[1] | join(", ") }}\right)
$$

Vectơ thứ nhất có $w = 0$: đó là một hướng trong ảnh nguồn mà dọc theo nó $F$ không thay đổi. Vectơ thứ hai có $w = 1$: đó là một điểm của ảnh nguồn rơi vào $P$. Vậy $P$ được chạm tới, và bởi cả một đường thẳng các điểm nguồn: điểm đó cộng với mọi bội của hướng kia. Một vectơ đơn lẻ không thể nói được cả hai điều.
{%- else -%}
Ở đây cột đó là $h - P = ({{ s.last | join(", ") }})$, không phải là bội của $({{ s.u | join(", ") }})$. Vì vậy hàng 2 của $M$ không còn là bội của hàng 1, phép khử để lại phần tử trụ ở cột 1 và cột 3, và $M$ có **hạng 2**. Có một ẩn tự do, nên một cơ sở của không gian null có **một** vectơ: số cột trừ đi hạng, $3 - 2$.

$$
({{ s.kernel[0] | join(", ") }})
$$

Nó có $w = 0$: đó là một hướng trong ảnh nguồn mà dọc theo nó $F$ không thay đổi. Không bội nào của nó có $w = 1$, nên không điểm nào của ảnh nguồn rơi vào $P$. Với một $P$ khác, cột thứ ba có thể cũng là một bội của $({{ s.u | join(", ") }})$. Khi đó hạng sẽ là 1, và cơ sở sẽ có hai vectơ.
{%- endif %}

![Bên trái là ảnh nguồn, bên phải là ảnh đầu ra. Mọi đầu ra của $F$ nằm trên đường màu tím. Đường màu xanh lá bên trái chứa các điểm nguồn mà $F$ đưa tới điểm xanh lá bên phải{% if s.rank == 1 %}; đường màu cam chứa các điểm mà nó đưa tới $P${% else %}; $P$ (rỗng) nằm ngoài đường màu tím, và không điểm nào chạm tới nó{% endif %}.](figure:flat_estimate)

Mọi đầu ra của $F$ đều bằng $h$ cộng một bội của $({{ s.u | join(", ") }})$. Vậy cả ảnh nguồn rơi lên một đường thẳng của ảnh đầu ra, đường màu tím. Đường này cắt {{ "cột" if second.line == "column" else "hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ tại điểm $({{ s.reached | join(", ") }})$, và không cắt ở đâu khác.

Các điểm nguồn được đưa tới đó là nghiệm của $H z = ({{ s.reached | join(", ") }}) - h = ({{ s.moved | join(", ") }})$. Cả hai phương trình nói cùng một điều, ${{ s.equation }}$. Với ${{ second.pin }} = {{ second.pin_value }}$, điều đó xác định ${{ s.kept }}$. Các nghiệm khác nằm dọc theo hướng mà $H$ đưa về 0:

$$
z = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

Một nghiệm cộng với không gian null của $H$ cho ra tất cả các nghiệm. Với một điểm đầu ra nằm ngoài đường màu tím, không có nghiệm nào.

$F$ ra như vậy vì ba điểm đích của các cặp điểm khớp nằm trên một đường thẳng. Một phép biến dạng được khớp theo chúng ép dẹt cả bức ảnh lên đường thẳng đó.
{%- else -%}
![Ba điểm nguồn và $Q$ đều nằm trên đường màu xanh lá ${{ s.line }}$. Ba con số của nó tạo thành một cơ sở của không gian null của $K$.](figure:points_on_line)

Ba điểm nguồn nằm trên một đường thẳng, ${{ s.line }}$. Vì vậy hàng 3 của $K$ là một tổ hợp của hàng 1 và hàng 2, phép khử để lại một hàng toàn số 0, và $K$ có **hạng 2**. Có một ẩn tự do, và không gian null có một vectơ cơ sở:

$$
n = ({{ s.null | join(", ") }})
$$

Số chiều của nó là số cột trừ đi hạng, $3 - 2$. Vectơ này chứa ba con số của đường thẳng: $n \cdot (x_i, y_i, 1) = 0$ nói rằng điểm $i$ nằm trên đường đó.

Sau phép khử, vế phải là $\left({{ s.z | join(", ") }}\right)$. Phần tử cuối của nó cũng bằng 0, nên hàng toàn số 0 đọc là $0 = 0$, và hệ có nghiệm. Nghiệm có ${{ second.pin }} = 0$ là $\left({{ s.member | join(", ") }}\right)$, tức là hàng $x' = {{ s.formula }}$. Các nghiệm khác nằm dọc theo không gian null:

$$
r = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

Một nghiệm cộng với không gian null cho ra tất cả các nghiệm. $Q$ nằm trên đường thẳng của ba điểm, nên $n \cdot ({{ second.Q | join(", ") }}, 1) = 0$, và phần $\lambda\,n$ không làm thay đổi $x'$ của nó. Mọi nghiệm đều cho $Q$ giá trị $x' = {{ s.k }}$. Tại một điểm nằm ngoài đường đó, các nghiệm cho những giá trị khác nhau. Ba cặp điểm khớp trên một đường thẳng chỉ cho biết các điểm của đường đó đi đâu, và không nói gì về phần còn lại của bức ảnh.
{%- endif %}

Một ma trận suy biến không có nghĩa là "vô nghiệm". Nó có nghĩa là vô nghiệm với hầu hết các vế phải, và có cả một đường thẳng nghiệm với các vế phải còn lại.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *None, One or a Line of Them*.

<!-- page -->

## Một câu hỏi, bốn mảnh ghép

Cả khối này hỏi một câu về hệ $Ax = b$: nó có bao nhiêu nghiệm, và đó là những nghiệm nào. Bốn checkpoint đã trả lời câu đó cho một phép biến dạng.

**Phép khử** đã tìm ra phép biến dạng. $U$ có ba phần tử trụ, không phần tử nào bằng 0, nên mỗi hàng của $G$ là nghiệm duy nhất của hệ của nó.

![Tam giác của ba điểm nguồn và tam giác của các điểm đích của chúng, các góc theo thứ tự của các cặp điểm khớp. Màu xanh dương nghĩa là diện tích có dấu dương, màu đỏ là âm.](figure:triangle_areas)

**Định thức** đã có sẵn trong các cặp điểm khớp. Tích của ba phần tử trụ là $\det K = {{ show.detK }}$: gấp đôi diện tích có dấu của tam giác tạo bởi ba điểm nguồn, theo quy tắc dấu của checkpoint 2. Với ba điểm đích, con số tương ứng là ${{ show.detD }}$. Và ${{ show.detD }} / {{ show.detK_br }} = {{ show.det }}$ chính là $\det A$: phép biến dạng đã nhân diện tích của tam giác này như cách nó nhân mọi diện tích.

**Ma trận nghịch đảo** tồn tại vì $\det A$ khác 0. Mỗi điểm của ảnh đầu ra có đúng một điểm nguồn, và $N$ tìm ra điểm đó.

**Hạng và không gian null** vào cuộc ở nơi định thức bằng 0. {% if case == "landings" -%}
Trong ước lượng thứ hai của bạn, chính phép biến dạng bị mất hạng. Một điểm đầu ra hoặc không có điểm nguồn nào, hoặc có cả một đường thẳng điểm nguồn, và không gian null của $M$ cho bạn biết trường hợp nào đúng với $P$. Một lượt làm bài khác có thể cho thấy kiểu hỏng còn lại: ba điểm nguồn nằm trên một đường thẳng, khi đó chính hệ phương trình để tìm phép biến dạng bị mất hạng.
{%- else -%}
Trong ước lượng thứ hai của bạn, hệ phương trình để tìm phép biến dạng bị mất hạng. Nó hoặc vô nghiệm, hoặc có cả một đường thẳng nghiệm, và không gian null chứa hiệu của hai nghiệm bất kỳ. Một lượt làm bài khác có thể cho thấy kiểu hỏng còn lại: ba điểm đích nằm trên một đường thẳng, khi đó hệ không có vấn đề gì nhưng phép biến dạng nó cho ra không có ma trận nghịch đảo.
{%- endif %}

Trong OpenCV, ba mảnh ghép đầu có tên riêng. `cv2.getAffineTransform` giải hệ của checkpoint 1, bằng phép khử có đổi chỗ hàng. `cv2.invertAffineTransform` tạo ra $N$ của checkpoint 3, và `cv2.warpAffine` chạy vòng lặp cần đến nó. Mảnh ghép thứ tư là lý do code ước lượng một phép biến dạng từ các cặp điểm khớp phải kiểm tra trước rằng các điểm của nó không nằm trên một đường thẳng.

## Xong khối này

Khi bài kiểm tra cuối khối này được chấp nhận, khối *Linear systems, inverses and determinants* đã xong.

Khối tiếp theo là *Bases, change of basis and orthogonality*.
