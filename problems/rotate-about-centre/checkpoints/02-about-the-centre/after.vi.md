## Phép quay làm quay cả phép dịch đầu tiên

Phép dịch một đoạn $-c$ tác động trước, nên nó đứng bên phải, sát điểm. Phép dịch trở lại tác động sau cùng và đứng bên trái. Viết cả $R$ với ba hàng và ba cột:

$$
M = T(c)\,R\,T(-c) = {{ about.show.Tc | tex }} {{ about.show.R3 | tex }} {{ about.show.Tmc | tex }}
$$

Nhân hai bước đầu:

$$
R\,T(-c) = {{ about.show.RTmc | tex }}
$$

Hãy nhìn cột cuối. Nó là $-Rc$, không phải $-c = ({{ about.show.minus_c | join(", ") }})$: phép quay đến sau phép dịch, nên nó làm quay cả phép dịch. Vì thế hai phép dịch không triệt tiêu nhau. Bước thứ ba cộng $c$ vào cột đó:

$$
M = {{ about.show.M | tex }} = \begin{bmatrix} R & c - Rc \\ 0 & 1 \end{bmatrix}
$$

Ở vế phải, $M$ được viết theo **khối** (blocks): $R$ thay cho bốn phần tử của nó, và $c - Rc$ thay cho hai phần tử của cột cuối. Cột đó không phải $c$, cũng không phải $-c$.

## Phép thử: tâm có đứng yên không?

$M$ đưa tâm tới $Rc + (c - Rc) = c$, đúng như phải thế khi mọi thứ quay quanh nó. Hãy dùng phép thử này với mọi ma trận được cho là quay quanh một điểm. Cũng ba thừa số đó theo thứ tự ngược lại, $T(-c)\,R\,T(c)$, thì không qua được: chúng đưa $c$ tới $2Rc - c = ({{ about.show.centre_goes | join(", ") }})$.

![Bên trái: $M$ của bạn (nét đứt: trước khi quay). Bên phải: các thừa số theo thứ tự ngược lại, một phép quay quanh $-c$ mang bức ảnh đi xa (màu đỏ).](figure:two_products)

Với hệ số scale bằng 1, `cv2.getRotationMatrix2D` của OpenCV trả về hai hàng đầu của ma trận này. Các công thức dài ở cột cuối của nó chính là $c - Rc$, viết ra đầy đủ.

## Tiếp theo

Một khối quay và một cột: thị giác máy tính dùng ma trận dạng này để ghi lại vị trí của một camera. Camera nằm trong không gian, và thường có nhiều camera nối tiếp nhau.
