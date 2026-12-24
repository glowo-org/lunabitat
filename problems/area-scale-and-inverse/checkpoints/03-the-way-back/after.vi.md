{%- set fwd = affine.mode == "forward" -%}
{%- set g = "M" if fwd else "N" -%}
{%- set q = "N" if fwd else "M" -%}
{%- set sh = affine.show -%}
## Bước làm sau cùng được hoàn tác trước

${{ g }}$ của bạn nhân điểm $z$ với khối $A$ trước, rồi cộng thêm phép dịch $t$: $w = Az + t$. Để đi từ $w$ về $z$, hãy bỏ phép dịch trước, rồi mới hoàn tác $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Điểm của bạn, trên đường đi và trên đường về ($y$ hướng xuống). Bước làm sau cùng được hoàn tác trước.](figure:the_way_back)

Vậy đường quay về có khối $A^{-1}$ và phép dịch $-A^{-1} t$. Với các số của bạn, $\det A = {{ sh.det_work }} = {{ sh.det }}$ và

$$
A^{-1} = {% if sh.det < 0 %}-{% endif %}\frac{1}{ {{ sh.det | abs }} } {{ sh.adj | tex }} = {{ sh.Ainv | tex }} \qquad -A^{-1} t = -{{ sh.Ainv | tex }} {{ sh.t | tex }} = {{ sh.tinv | tex }}
$$

$$
{{ q }} = {{ sh.inverse | tex }}
$$

{% if fwd -%}
Điểm ảnh $w = ({{ affine.w | join(", ") }})$ của ảnh ra đọc màu tại
{%- else -%}
Điểm mốc ở $w = ({{ affine.w | join(", ") }})$ hiện ra trong ảnh ra tại
{%- endif %}

$$
z = A^{-1}(w - t) = {{ sh.Ainv | tex }} {{ sh.s | tex }} = {{ sh.z | tex }}
$$

## Không phải $-t$

Lỗi hay gặp là viết $-t = ({{ sh.minus_t | join(", ") }})$ vào cột cuối. Ma trận đó hoàn tác $A$ trước rồi mới tới phép dịch, tức là ngược thứ tự. Chỉ cần một điểm là thấy ngay. ${{ g }}$ đưa gốc toạ độ tới $t$, nên đường quay về phải đưa $t$ về gốc toạ độ. ${{ q }}$ làm được: $A^{-1} t - A^{-1} t = 0$. Còn ma trận có $-t$ lại đưa nó tới $A^{-1} t - t = ({{ sh.back_wrong | join(", ") }})$.

Để kiểm tra khối bạn tìm được, hãy nhân nó với $A$: kết quả phải là $I$. Nếu quên phép chia, bạn được ${{ sh.det }}\,I$.

## Thêm một hàng thứ ba

*Order of Composition* đã thêm cho ánh xạ loại này một hàng thứ ba, $(0, 0, 1)$. Khi đó đường quay về là nghịch đảo của một ma trận ba hàng ba cột, và hai hàng đầu của nó chính là những gì bạn đã viết:

$$
\begin{bmatrix} A & t \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} t \\ 0 & 1 \end{bmatrix}
$$

`cv2.warpAffine(src, M, size)` nhận ánh xạ từ ảnh nguồn tới ảnh ra, rồi tự lấy nghịch đảo như bạn vừa làm. Nếu bạn đưa cho nó ma trận của chiều ngược lại, nó không báo lỗi gì, chỉ cho ra một bức ảnh sai.

## Tiếp theo

Công thức của ma trận nghịch đảo chia cho $ad - bc$. Tiếp theo là một ma trận mà con số như vậy có thể bằng 0.
