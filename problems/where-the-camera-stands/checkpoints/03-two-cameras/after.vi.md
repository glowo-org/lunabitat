## Ra khỏi máy ảnh 1, vào máy ảnh 2

Dẫn điểm ra khỏi máy ảnh 1. Đó lại là checkpoint 2: bỏ phép tịnh tiến đi, rồi hoàn tác phép quay bằng ma trận chuyển vị của nó.

$$
X = R_1^\top (X_1 - t_1)
$$

Rồi đưa nó vào máy ảnh 2:

$$
X_2 = R_2\,X + t_2 = R_2 R_1^\top (X_1 - t_1) + t_2
$$

So sánh với $X_2 = R_{12}\,X_1 + t_{12}$:

$$
R_{12} = R_2\,R_1^\top \qquad t_{12} = t_2 - R_{12}\,t_1
$$

Đọc tích từ phải sang trái, như mọi khi: $R_1^\top$ đứng cạnh điểm và tác động trước, dẫn ra khỏi máy ảnh 1. Rồi $R_2$ dẫn vào máy ảnh 2.

{% if pair.aligned == 1 %}$R_1$ của bạn chỉ chuyển các toạ độ sang chỗ khác và đổi dấu, và ma trận chuyển vị của nó cũng vậy:

$$
R_1^\top = {{ k3.R1t }}
$$

Nhân $R_2$ với nó ở bên phải sẽ chuyển các **cột** của $R_2$ sang chỗ khác và đổi dấu một vài cột. Không có gì phải cộng:{% else %}$R_2$ của bạn chỉ chuyển các toạ độ sang chỗ khác và đổi dấu. Trước tiên hãy chuyển vị $R_1$:

$$
R_1^\top = {{ k3.R1t }}
$$

Nhân nó với $R_2$ ở bên trái sẽ chuyển các **hàng** của nó sang chỗ khác và đổi dấu một vài hàng. Không có gì phải cộng:{% endif %}

$$
R_{12} = \frac{1}{ {{ pair.den }} } {{ k3.N12 | tex }}
$$

## Điểm

Bỏ phép tịnh tiến của máy ảnh 1 đi, rồi áp dụng $R_{12}$:

$$
X_1 - t_1 = {{ k3.shifted | tex }}
$$

$$
\begin{aligned} {{ k3.N12_work[0] }} \\ {{ k3.N12_work[1] }} \\ {{ k3.N12_work[2] }} \end{aligned}
$$

$$
R_{12}\,(X_1 - t_1) = {{ k3.turned | tex }} \qquad X_2 = {{ k3.turned | tex }} + {{ pair.t2 | tex }} = {{ k3.X2 | tex }}
$$

Trên đường đi, toạ độ thân của $P$ là $X = R_1^\top (X_1 - t_1) = ({{ k3.W | join(", ") }})$.

![Cùng cảnh đó trong toạ độ của máy ảnh 1. Máy ảnh 1 ở gốc và nhìn dọc theo $z_1$. Đường tím nối hai máy ảnh.](figure:seen_from_one)

## Phép tịnh tiến giữa hai máy ảnh

Với một điểm, đường đi qua $X_1 - t_1$ là ngắn nhất. Với cả một ảnh độ sâu, bạn sẽ tính tư thế một lần:

$$
t_{12} = t_2 - R_{12}\,t_1 = {{ k3.t12 | tex }}
$$

rồi tính $X_2 = R_{12}\,X_1 + t_{12}$ cho mọi điểm. Hãy kiểm tra trên $P$: $R_{12}\,X_1 = ({{ k3.R12X1 | join(", ") }})$, và cộng thêm $t_{12}$ lại cho $({{ k3.X2 | join(", ") }})$.

Như ở checkpoint 2, $t_{12}$ là gốc của hệ toạ độ cũ nhìn từ hệ toạ độ mới: đó là chỗ máy ảnh 1 đứng, trong toạ độ của máy ảnh 2. Độ dài của nó là khoảng cách giữa hai máy ảnh, tức đường tím. Stereo gọi nó là **đường cơ sở (baseline)**.

<!-- page -->

## Vẫn là một phép quay

$R_{12}$ là tích của hai ma trận trực giao. Hãy thử nó:

$$
R_{12}^\top R_{12} = (R_2 R_1^\top)^\top (R_2 R_1^\top) = R_1 R_2^\top R_2 R_1^\top = R_1 R_1^\top = I
$$

Chuyển vị của một tích đảo ngược thứ tự (*Points as Rows*), rồi cặp ở giữa triệt tiêu, và sau đó là cặp ở ngoài. Vậy tích của các ma trận trực giao là ma trận trực giao. Bạn có thể thấy điều đó trên các số của mình. Cột thứ nhất của $R_{12}$ có độ dài 1: ${{ k3.column }}$, tức là ${{ pair.den }}^2$. Và hai cột đầu vuông góc với nhau: ${{ k3.columns_dot }}$.

Độ dài được giữ nguyên trên suốt đường đi. $X_1 - t_1$, $X$ và $X_2 - t_2$ là cùng một mũi tên, từ gốc của thân tới $P$, viết trong ba hệ toạ độ. Bình phương độ dài của nó là ${{ k3.from_origin[0] }}$ trong máy ảnh 1 và ${{ k3.from_origin[1] }}$ trong máy ảnh 2.

## Ba cách làm sai

**Quên chuyển vị.** Với $R_2 R_1$, điểm bị quay bởi phép quay của máy ảnh 1 thêm một lần nữa, trong khi phép quay đó phải được hoàn tác:

$$
R_2 R_1 = \frac{1}{ {{ pair.den }} } {{ k3.not_transposed | tex }}
$$

**Sai thứ tự.** $R_1^\top R_2$ có đúng hai ma trận:

$$
R_1^\top R_2 = \frac{1}{ {{ pair.den }} } {{ k3.swapped | tex }}
$$

Nhưng ma trận đứng cạnh điểm tác động trước, và điểm đang ở trong máy ảnh 1. Vì thế $R_1^\top$ phải đứng ở bên phải.

**Trừ các phép tịnh tiến nguyên như vậy.** $R_{12}\,X_1 + t_2 - t_1$ cho $({{ k3.plain | join(", ") }})$. Nhưng $t_1$ được viết dọc theo các trục của máy ảnh 1, còn $t_2$ dọc theo các trục của máy ảnh 2. Trước khi chúng gặp nhau, $t_1$ phải được quay vào máy ảnh 2: đó là $R_{12}\,t_1$ trong $t_{12}$.

Cả ba đều cho những con số trông hợp lý. Phép thử của phần trước không thể bắt được hai cách đầu, vì mọi tích của các phép quay đều là một phép quay, còn cách thứ ba có phép quay đúng. Thứ bắt được chúng là một điểm mà bạn theo dõi được bằng tay, như bạn đã làm ở đây.

## Tiếp theo

Cơ sở trực chuẩn không chỉ dành cho máy ảnh. Checkpoint cuối cùng dùng một cơ sở như vậy trên một mảnh điểm ảnh.
