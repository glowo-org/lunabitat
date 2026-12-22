## Ma trận đổi bên

$$
l = F^\top x' = {{ Ft | tex }} {{ x2 | tex }} = {{ line1 | tex }}
$$

Trong $x' \cdot (F y)$, ma trận đứng cùng $y$. Trong $(F^\top x') \cdot y$, nó đứng cùng $x'$. **Muốn chuyển một ma trận từ bên này sang bên kia của một tích vô hướng (dot product), hãy chuyển vị (transpose) nó.**

Vì sao? Trong $x'^\top F y$ bạn được dời dấu ngoặc: đó là $(x'^\top F)\,y$, một hàng nhân với $y$. Vậy hàng đó là $l^\top$. Chuyển vị nó, và thứ tự bị đảo ngược, như ở checkpoint 2: $l = (x'^\top F)^\top = F^\top x'$.

Đặt chính $x$ của bạn vào chỗ của $y$, và bạn được lại $s$:

$$
l \cdot x = {{ s_by_line1 }} = {{ s }}
$$

Điều này đúng với mọi ma trận $A$, và các vectơ $x$ và $y$ có kích thước phù hợp:

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

vì cả hai vế đều là số $x^\top A^\top y$.

## Một ma trận, hai bức ảnh

$F x$ là đường thẳng mà $x$ cho trong ảnh thứ hai. $l = F^\top x'$ là đường thẳng mà $x'$ cho trong ảnh **thứ nhất**. Cùng một $F$ dùng cho cả hai, và phép chuyển vị cho biết bạn đang ở ảnh nào.

![Ảnh thứ nhất: điểm $x$ của bạn và đường thẳng $l = F^\top x'$ (xanh lục){% if slip_is_line %}, cùng đường thẳng $F x'$ của lỗi bên dưới (đỏ, nét đứt){% endif %}. Ảnh thứ hai: đường thẳng $F x$ và điểm $x'$ của bạn.{% if near_after %} Chỗ nào một điểm trông như nằm trên một đường thẳng, thật ra nó lệch khỏi đường đó một chút.{% endif %}](figure:both_lines)

Lỗi hay gặp là chuyển $F$ sang điểm kia mà không chuyển vị nó. Khi đó $F x' = ({{ slip | join(', ') }})$, và tích vô hướng của nó với $x$ của bạn là

$$
{{ t_by_slip }} = {{ t }}
$$

chứ không phải ${{ s }}$.

## Tiếp theo

Còn lại một tích: một ma trận với chính chuyển vị của nó.
