{%- set fwd = affine.mode == "forward" -%}
{%- set g = "M" if fwd else "N" -%}
{%- set q = "N" if fwd else "M" -%}
{%- set sh = affine.show -%}
## Bước làm sau cùng được hoàn tác trước

${{ g }}$ của bạn làm hai việc với một điểm $z$. Trước hết nó nhân điểm đó với khối $A$, rồi nó cộng thêm phép dời $t$:

$$
w = A z + t \qquad A = {{ sh.A | tex }} \qquad t = {{ sh.t | tex }}
$$

Để đi từ $w$ về $z$, hãy bỏ phép dời trước, rồi mới hoàn tác $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Điểm của bạn, trên đường đi và trên đường về. Trái: ${{ g }}$ nhân với $A$, rồi cộng $t$. Phải: ${{ q }}$ bỏ $t$ đi, rồi hoàn tác $A$. Bước làm sau cùng được hoàn tác trước.](figure:the_way_back)

Vậy đường quay về có khối $A^{-1}$ và phép dời $-A^{-1} t$. Với các số của bạn, $\det A = {{ sh.det_work }} = {{ sh.det }}$ và

$$
A^{-1} = {% if sh.det < 0 %}-{% endif %}\frac{1}{ {{ sh.det | abs }} } {{ sh.adj | tex }} = {{ sh.Ainv | tex }} \qquad -A^{-1} t = -{{ sh.Ainv | tex }} {{ sh.t | tex }} = {{ sh.tinv | tex }}
$$

$$
{{ q }} = {{ sh.inverse | tex }}
$$

## Không phải $-t$

Cột cuối của ${{ q }}$ là $({{ sh.tinv | join(", ") }})$, không phải $-t = ({{ sh.minus_t | join(", ") }})$. Một ma trận có khối $A^{-1}$ và cột cuối $-t$ hoàn tác $A$ trước rồi mới hoàn tác phép dời: theo cùng thứ tự mà các bước đã được làm. Nhưng phép dời được làm sau cùng, nên nó phải được bỏ đi trước. *Order of Composition* đã gặp điều tương tự ở phép quay quanh một tâm: cột cuối của nó là $c - Rc$, không phải $c$ hay $-c$.

Một điểm là đủ để phân biệt hai ma trận. ${{ g }}$ đưa gốc toạ độ tới $t$, nên đường quay về phải đưa $t$ về gốc toạ độ. ${{ q }}$ làm được: $A^{-1} t - A^{-1} t = 0$. Ma trận có $-t$ lại đưa nó tới $A^{-1} t - t = ({{ sh.back_wrong | join(", ") }})$.

![Phép thử với gốc toạ độ. ${{ g }}$ đưa $0$ tới $t$ (xanh mòng két), và ${{ q }}$ đưa $t$ về $0$ (xanh lá). Ma trận có cột cuối $-t$ thì lại đưa $t$ tới $A^{-1}t - t$ (xám, nét đứt).](figure:origin_test)

## Hai lỗi trong công thức

**Quên phép chia.** Riêng ma trận đã đổi chỗ, nhân với $A$, cho

$$
{{ sh.adj | tex }} {{ sh.A | tex }} = {{ [[sh.det, 0], [0, sh.det]] | tex }}
$$

Đây là ${{ sh.det }}$ lần ma trận đơn vị: một điểm $x$ không quay về $x$, mà về ${{ sh.det }}\,x$. Diện tích cũng cho bạn biết điều đó. Ma trận đã đổi chỗ có cùng định thức với $A$, là ${{ sh.det }}$, nhưng đường quay về cần ${{ sh.det_inverse }}$.

**Quên đổi chỗ.** Đổi dấu hai phần tử nhưng để nguyên đường chéo, thì tích với $A$ là

$$
{{ sh.no_swap | tex }} {{ sh.A | tex }} = {{ sh.no_swap_product | tex }}
$$

Không phép chia nào biến kết quả này thành ma trận đơn vị. Điều đó chỉ được khi hai phần tử trên đường chéo của ma trận bằng nhau.

Một dòng tính toán tìm ra cả hai lỗi: nhân thứ bạn nghĩ là $A^{-1}$ với $A$, và kiểm tra xem bạn có được $I$ không.

## Điểm cần tìm

{% if fwd -%}
Pixel ra $w = ({{ affine.w | join(", ") }})$ đến từ điểm $z$ của ảnh nguồn có $Az + t = w$.
{%- else -%}
Vòng lặp tô pixel ra $z$ bằng màu tại $Az + t$. Vậy điểm mốc ở $w = ({{ affine.w | join(", ") }})$ hiện ra tại pixel $z$ có $Az + t = w$.
{%- endif %} Bỏ phép dời đi, $w - t = ({{ sh.s | join(", ") }})$, rồi hoàn tác $A$:

$$
z = A^{-1}(w - t) = {{ sh.Ainv | tex }} {{ sh.s | tex }} = {{ sh.z | tex }}
$$

Đưa nó qua ${{ g }}$ thì nó lại rơi vào $({{ affine.w | join(", ") }})$.

Với một điểm, bạn hoàn toàn không cần ma trận nghịch đảo. $Az = w - t$ là một hệ hai phương trình,

$$
{{ sh.eq1 }} = {{ sh.s[0] }} \qquad {{ sh.eq2 }} = {{ sh.s[1] }}
$$

và phép khử cho cùng $z$ đó mà không cần tính $A^{-1}$.

**Giải hay nghịch đảo?** Với một hệ $Mx = b$, code giải hệ chứ không nghịch đảo: `np.linalg.solve(M, b)`, không phải `np.linalg.inv(M) @ b`. Tính ma trận nghịch đảo tốn khoảng gấp ba lần phép phân tích $M = LU$ của *Three Matches, One Affine Map*. Nhân với nó sau đó cũng không nhanh hơn hai lần giải hệ tam giác, và với số thực dấu phẩy động (floating point) thì đáp án kém chính xác hơn. Phép biến dạng là ngoại lệ. Ở đó chính ma trận nghịch đảo là thứ vòng lặp cần: một ma trận nhỏ để đưa cho thư viện, hoặc để ghép với các ánh xạ khác. Với hai hay ba hàng, cả chi phí lẫn độ chính xác đều không thành vấn đề.

<!-- page -->

## Thêm một hàng thứ ba

*Order of Composition* đã thêm cho ánh xạ như thế một hàng thứ ba, $(0, 0, 1)$, để các ánh xạ có phép dời nhân được với nhau như mọi ma trận khác. Khi đó đường quay về là ma trận nghịch đảo của một ma trận ba hàng ba cột. Viết theo khối:

$$
\begin{bmatrix} A & t \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} t \\ 0 & 1 \end{bmatrix}
$$

Nhân hai ma trận để kiểm tra: khối là $A^{-1} A = I$, và cột cuối là $A^{-1} t - A^{-1} t = 0$. Với các số của bạn,

$$
{{ sh.inverse3 | tex }} {{ sh.G3 | tex }} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

## Các thư viện làm gì với nó

**`cv2.warpAffine(src, M, size)`** nhận ánh xạ từ ảnh nguồn tới ảnh ra. Nó nghịch đảo ánh xạ đó, như bạn đã làm, rồi lặp qua các pixel của ảnh ra. Với cờ `cv2.WARP_INVERSE_MAP`, nó coi ma trận là ánh xạ từ ảnh ra về ảnh nguồn và bỏ qua bước nghịch đảo. Nếu bạn đưa ma trận của chiều sai, bạn không nhận được lỗi nào: bức ảnh chỉ quay theo chiều kia và dời tới chỗ khác.

**`cv2.invertAffineTransform(M)`** trả về ma trận của checkpoint này, $A^{-1}$ với $-A^{-1} t$ bên cạnh.

**Nhãn đi tới, pixel kéo về.** Khi một bước tăng cường dữ liệu biến dạng một ảnh huấn luyện, các điểm mốc và các góc của khung bao (box) là điểm của ảnh nguồn: chúng đi qua ánh xạ từ ảnh nguồn tới ảnh ra. Còn các pixel được lấy bằng ánh xạ từ ảnh ra về ảnh nguồn. Một chuỗi xử lý cần cả hai ma trận, và không được nhầm lẫn chúng.

**Đường quay về nhân diện tích với $1 / \det A$.** Từ $A^{-1} A = I$ và quy tắc cho tích, $\det(A^{-1}) \cdot \det A = 1$. Khối của bạn có định thức ${{ sh.det }}$, nên ma trận nghịch đảo của nó có ${{ sh.det_inverse }}$. Một phép biến dạng làm ảnh to ra được tính bằng một ánh xạ thu nhỏ.

## Tiếp theo

Công thức của ma trận nghịch đảo chia cho $ad - bc$. Một checkpoint sau xem xét một ma trận có thể không để lại gì để chia.
