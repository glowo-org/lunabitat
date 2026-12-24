## Mỗi biến tự do cho một vectơ

Cho một biến tự do bằng 1 và các biến tự do khác bằng 0, rồi để các hàng của dạng rút gọn cho ra phần còn lại. Làm như vậy một lần cho mỗi biến tự do: các vectơ bạn được là một cơ sở của không gian null. Mọi nghiệm khác là một tổ hợp của chúng, với hệ số chính là giá trị của các biến tự do trong nghiệm đó. Đáp án của bạn có thể là bội hoặc tổ hợp của các vectơ dưới đây.

**Ba đường thẳng.** Viết $p = (x, y, w)$. Các hàng của $R$ nói rằng

$$
{{ show.R_rows[0] }} = 0 \qquad {{ show.R_rows[1] }} = 0
$$

Có một biến tự do, ${{ show.free_R }}$. Cho nó bằng 1:

$$
p = {{ show.point | tex }}
$$

{% if mode == "meet" -%}
Đây là điểm ảnh ${{ show.pixel }}$. Trên mặt đường, các vạch kẻ song song với nhau, nhưng trong ảnh chúng chụm lại ở đúng điểm ảnh này: **điểm tụ (vanishing point)** của làn đường.

![Vẫn ba đường thẳng của bạn, giờ có số, và điểm ảnh nơi chúng gặp nhau.](figure:vanishing_point)
{%- else -%}
Nó kết thúc bằng 0, nên nó không phải là điểm ảnh: khung hình này chụp con đường từ ngay phía trên, và các vạch kẻ không bao giờ gặp nhau. Thứ chúng có chung là hướng, tức hai thành phần đầu của $p$: đây là **điểm ở vô cực (point at infinity)** của bài *Normals, Areas and Lines Through Points*.

![Vẫn ba đường thẳng của bạn, giờ có số. Chúng song song, và mũi tên xanh lục $d$ chỉ hướng chung của chúng: hai thành phần đầu của $p$.](figure:vanishing_point)
{%- endif %}

**Một đường thẳng.** Chỉ có một phần tử trụ nên còn hai biến tự do, ${{ show.first_free[0] }}$ và ${{ show.first_free[1] }}$, và vì thế có hai vectơ:

$$
{{ show.line[0] | tex }} \qquad {{ show.line[1] | tex }}
$$

Vectơ thứ nhất kết thúc bằng 0: nó là hướng mà $l_1$ chạy theo. Vectơ thứ hai là một điểm ảnh của $l_1$, ${{ show.line_pixel }}$. Các tổ hợp của chúng là mọi điểm của đường thẳng. Nếu chỉ có một vectơ, bạn chỉ được một điểm.

**Ba điểm.**

$$
M \quad \longrightarrow \quad {{ show.RM | tex }}
$$

{% if space == "plane" -%}
Có một biến tự do, {{ show.M_free }}, nên có một vectơ: ${({{ show.planes[0] | join(', ') }})}$. {% if show.planes != show.planes_whole %}Một bội của nó, viết bằng số nguyên, là{% else %}Đó là{% endif %} mặt phẳng ${ {{ show.plane_eqs[0] }} }$. Ba điểm không thẳng hàng nằm trên đúng một mặt phẳng.

![Ba điểm của bạn trong không gian, và mặt phẳng duy nhất đi qua chúng (xanh lục). Các đường nét đứt hạ từ mỗi điểm xuống mặt sàn $Z = 0$.](figure:planes_through_points)
{%- else -%}
Có hai biến tự do, {{ show.M_free | replace(' and ', ' và ') }}, nên có hai vectơ: ${({{ show.planes[0] | join(', ') }})}$ và ${({{ show.planes[1] | join(', ') }})}$. {% if show.planes != show.planes_whole %}Các bội của chúng, viết bằng số nguyên, là{% else %}Đó là{% endif %} hai mặt phẳng ${ {{ show.plane_eqs[0] }} }$ và ${ {{ show.plane_eqs[1] }} }$. Ba điểm của bạn nằm trên một đường thẳng trong không gian, nên một mặt phẳng có thể xoay quanh đường đó mà vẫn đi qua cả ba. Code khớp một mặt phẳng qua ba điểm đo được phải nhận ra trường hợp này và chọn các điểm khác.

![Ba điểm của bạn nằm trên một đường thẳng trong không gian (nét đứt). Mọi mặt phẳng chứa đường thẳng đó đều đi qua cả ba điểm; hình vẽ ba mặt phẳng như vậy, giống các trang sách quanh gáy sách.](figure:planes_through_points)
{%- endif %}

## Số cột trừ hạng

Mỗi phần tử trụ buộc một ẩn vào các ẩn khác, còn mỗi ẩn không có phần tử trụ thì tự do:

$$
\text{số chiều của không gian null} = \text{số cột} - \text{hạng}
$$

Với ba ma trận của bạn, đó là $3 - 2 = 1$, $3 - 1 = 2$ và $4 - {{ show.M_rank }} = {{ show.M_free_count }}$.

Lỗi hay gặp là sai dấu. Để giải ${{ show.R_rows[0] }} = 0$ theo $x$, bạn chuyển số hạng kia sang vế bên kia, và ở đó nó đổi dấu. Nếu chép nguyên cột của $R$, bạn được ${({{ show.point_copied | join(', ') }})}$, và nó không nằm trên $l_1$.

## Tiếp theo

Từ đầu tới giờ vế phải toàn số 0. Checkpoint tiếp theo đặt các con số vào đó.
