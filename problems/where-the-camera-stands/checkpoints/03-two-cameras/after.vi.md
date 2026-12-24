## Ra khỏi máy ảnh 1, vào máy ảnh 2

Bạn biết hai tư thế dẫn từ thân vào từng máy ảnh. Vậy hãy đi qua thân: hoàn tác tư thế thứ nhất, như ở checkpoint 2, rồi áp dụng tư thế thứ hai.

$$
X = R_1^\top (X_1 - t_1) = {{ k3.W | tex }} \qquad X_2 = R_2\,X + t_2 = {{ k3.X2 | tex }}
$$

Thay công thức thứ nhất vào công thức thứ hai, và thân robot biến mất:

$$
X_2 = R_2 R_1^\top (X_1 - t_1) + t_2
$$

Phép quay đứng trước $X_1$ chính là $R_{12}$:

$$
R_{12} = R_2\,R_1^\top = {{ k3.R2 }} {{ k3.R1t }} = \frac{1}{ {{ pair.den }} } {{ k3.N12 | tex }}
$$

Hãy đọc tích từ phải sang trái: $R_1^\top$ đứng cạnh điểm và dẫn ra khỏi máy ảnh 1, rồi $R_2$ dẫn vào máy ảnh 2.

![Cùng cảnh đó trong toạ độ của máy ảnh 1, không còn thân robot. Đường tím nối hai máy ảnh.](figure:seen_from_one)

Phần còn lại là phép tịnh tiến, $t_{12} = t_2 - R_{12}\,t_1 = ({{ k3.t12 | join(", ") }})$. Nó không phải là $t_2 - t_1$: hai vectơ này được đếm dọc theo trục của hai máy ảnh khác nhau, nên trước hết phải quay $t_1$ vào máy ảnh 2.

## Khi quên chuyển vị

$$
R_2\,R_1 = \frac{1}{ {{ pair.den }} } {{ k3.not_transposed | tex }}
$$

Ma trận này quay điểm theo phép quay của máy ảnh 1 thêm một lần nữa, trong khi đáng lẽ phải hoàn tác phép quay đó. Tích của các phép quay luôn là một phép quay, nên phép thử $Q^\top Q = I$ không phát hiện được lỗi này. Một điểm mà bạn tự tay theo dõi, như $P$, thì phát hiện được.

## Tiếp theo

Cơ sở trực chuẩn không chỉ dành cho máy ảnh. Checkpoint cuối cùng dùng một cơ sở như vậy cho một mảnh ảnh.
