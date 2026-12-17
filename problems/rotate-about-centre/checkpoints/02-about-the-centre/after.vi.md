## Bước cuối ở bên trái

Hãy viết cả phép quay $R$ với ba hàng và ba cột. Bước tác động đầu tiên là phép dịch một đoạn $-c$, nên nó đứng bên phải, sát điểm. Bước cuối đứng bên trái:

$$
M = T(c)\,R\,T(-c) = {{ about.show.Tc | tex }} {{ about.show.R3 | tex }} {{ about.show.Tmc | tex }}
$$

![Bức ảnh của bạn qua ba bước. Ở hình cuối, nó đã xoay quanh tâm $c$, và tâm đã về đúng chỗ.](figure:your_steps)

Nhân từ bên phải. Hai bước đầu gộp lại cho

$$
R\,T(-c) = {{ about.show.RTmc | tex }}
$$

Hãy nhìn cột cuối. Nó là $-Rc = ({{ about.show.minus_Rc | join(", ") }})$, không phải $-c = ({{ about.show.minus_c | join(", ") }})$. Phép quay đến sau phép dịch, nên nó xoay luôn phép dịch cùng với mọi thứ khác. Bước thứ ba cộng $c$ vào cột đó:

$$
M = {{ about.show.M | tex }} \qquad \text{với cột cuối} \quad c - Rc = ({{ about.c | join(", ") }}) - ({{ about.show.Rc | join(", ") }}) = ({{ about.show.t | join(", ") }})
$$

Sau ba phép nhân, cái còn lại là khối quay, không đổi, và một cột mới. Viết theo khối, trong đó $R$ thay cho bốn phần tử và $c - Rc$ thay cho hai:

$$
M = \begin{bmatrix} R & c - Rc \\ 0 & 1 \end{bmatrix}
$$

Nó đưa một điểm $q$ tới $Rq + c - Rc$, tức là $R(q - c) + c$: lại là ba bước đó. Và nó đưa tâm tới $Rc + c - Rc = c$. Tâm đứng yên, như phải thế khi mọi thứ xoay quanh nó. Đó là phép thử để kiểm tra mọi ma trận tự nhận là xoay quanh một điểm.

## Cũng ba ma trận đó, theo thứ tự ngược lại

Nếu bạn viết các thừa số theo thứ tự các bước được nói ra, bạn được

$$
T(-c)\,R\,T(c) = {{ about.show.M_swapped | tex }}
$$

Khối vẫn như cũ, còn cột thì là cột ngược dấu, $Rc - c$. Ma trận này dịch $+c$ trước và dịch $-c$ sau cùng. Nó cũng là một phép quay, nhưng quanh điểm $-c = ({{ about.show.minus_c | join(", ") }})$, nằm ngoài bức ảnh. Nó đưa tâm bức ảnh của bạn tới $2Rc - c = ({{ about.show.centre_goes | join(", ") }})$.

![Bên trái: $M$ của bạn, giữ tâm đứng yên. Bên phải: các thừa số theo thứ tự ngược lại, một phép quay quanh $-c$ mang bức ảnh đi xa (màu đỏ).](figure:two_products)

Ở đây còn hai ma trận sai nữa hay gặp, và cùng phép thử đó loại cả hai.

- $R$ với cột cuối toàn số 0 đến từ việc cho hai phép dịch triệt tiêu nhau. Nếu đứng sát nhau thì chúng triệt tiêu thật, vì $T(c)\,T(-c)$ là ma trận đơn vị. Nhưng $R$ đứng giữa chúng, và $R\,T(-c)$ không bằng $T(-c)\,R$.
- $R$ với chính $c$ ở cột cuối là $T(c)\,R$: một phép quay quanh gốc toạ độ, rồi dịch một đoạn $c$, thiếu bước đầu tiên.

<!-- page -->

## Ma trận mà OpenCV đưa cho bạn

`cv2.getRotationMatrix2D(center, angle, scale)` trả về hai hàng đầu của đúng ma trận này, để `cv2.warpAffine` dùng. Nó bỏ hàng $(0, 0, 1)$, vì hàng đó không bao giờ đổi. *Affine Warp* được xây trên một ma trận như vậy, hai hàng và ba cột. Với $\alpha = \cos(\text{angle})$, $\beta = \sin(\text{angle})$ và hệ số scale bằng 1, tài liệu của OpenCV ghi kết quả là

$$
\begin{bmatrix} \alpha & \beta & (1 - \alpha)\,c_x - \beta\,c_y \\ -\beta & \alpha & \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

Cột cuối trông như một công thức phải học thuộc. Thật ra nó chỉ là $c - Rc$, viết ra cho khối quay đứng cạnh nó:

$$
\begin{bmatrix} c_x \\ c_y \end{bmatrix} - \begin{bmatrix} \alpha & \beta \\ -\beta & \alpha \end{bmatrix} \begin{bmatrix} c_x \\ c_y \end{bmatrix} = \begin{bmatrix} (1 - \alpha)\,c_x - \beta\,c_y \\ \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

Để ý rằng dấu trừ của khối nằm ở sin bên dưới, chứ không ở sin bên trên như trên giấy kẻ ô. OpenCV đếm góc ngược chiều kim đồng hồ khi bạn nhìn bức ảnh, và trong ảnh thì $y$ hướng xuống. *Rotation, Scale, Shear, Mirror* đã cho thấy điều đó làm gì với một ma trận quay.

Một hệ số scale khác 1 nhân vào $\alpha$ và $\beta$, và không gì khác thay đổi. Đó là một phép phóng to đều quanh tâm, và checkpoint 1 đã cho thấy vì sao nó đứng trước hay sau phép quay cũng không sao.

## Mọi phép quay quanh một điểm là một phép quay, rồi một phép dịch

Đọc $M$ thêm một lần, như tích của chỉ hai ma trận:

$$
M = T(c - Rc)\,R
$$

![$M$ của bạn thành hai bước: một phép quay quanh góc ảnh (mờ), rồi một phép dịch duy nhất một đoạn $c - Rc$, đưa tâm đã bị xoay $Rc$ về lại $c$.](figure:turn_then_shift)

Vậy phép quay quanh tâm là một phép quay quanh gốc toạ độ, tiếp theo là một phép dịch. Mọi ma trận gồm một khối quay $R$ và một cột $t$ đều làm như vậy: nó quay, rồi nó dịch. Phép quay quanh $c$ chỉ đặc biệt ở cái cột đi kèm.

## Tiếp theo

Những ma trận có dạng này, một khối quay và một cột, là cách thị giác máy tính ghi lại vị trí của một camera. Camera sống trong không gian, và thường có nhiều camera nối tiếp nhau.
