## Luồng của bạn

Đường chéo được cộng $\lambda = {{ k4.lam }}$, và vế phải được cộng $\lambda\,f_0 = {{ k4.lam_prior | tex }}$:

$$
{{ k4.Np | tex }} f = {{ k4.rp | tex }} \qquad f = {{ k4.flow | tex }}
$$

![Cửa sổ trên cạnh của bạn. Đường xanh lá nét đứt chứa các luồng mà các điểm ảnh thật thích nhất. Đoạn xám hạ từ tiên nghiệm $f_0$ xuống đường đó theo một góc vuông, và kết thúc ở vòng tròn rỗng. Luồng của bạn, chấm xanh lá, nằm trên đoạn xám ở giữa hai điểm đó. Điểm ảnh 1 màu xanh dương, điểm ảnh 2 màu cam, điểm ảnh 3 màu xanh ngọc.](figure:edge_prior_path)

## Vuông góc với cạnh và dọc theo cạnh

Hãy tách luồng (flow) của bạn như ở checkpoint 2. Hướng vuông góc với cạnh (edge) là $n = {{ k4.n_pair }}$, và hướng dọc theo cạnh là ${{ k4.t_pair }}$, vuông góc với $n$.

**Vuông góc với cạnh**, cả hai bên đều có ý kiến. Các điểm ảnh thật muốn $n \cdot f = {{ k4.level }}$, đường thẳng của các luồng bình phương tối thiểu (least squares) của chúng. Tiên nghiệm (prior) có $n \cdot f_0 = {{ k4.across_prior }}$. Luồng của bạn có $n \cdot f = {{ k4.across_flow }}$, nằm giữa hai số đó. Nó là trung bình của chúng, với các trọng số (weight) bạn đã gặp ở checkpoint 2: ${{ k4.size }}$ cho dữ liệu và $\lambda = {{ k4.lam }}$ cho tiên nghiệm.

$$
{{ k4.across_work }} = {{ k4.across_flow }}
$$

**Dọc theo cạnh**, chỉ tiên nghiệm có ý kiến. Lấy tích vô hướng (dot product) của tiên nghiệm và của luồng của bạn với ${{ k4.t_pair }}$:

$$
{{ k4.along_prior_work }} = {{ k4.along_prior }} \qquad {{ k4.along_flow_work }} = {{ k4.along_flow }}
$$

Chúng bằng nhau hoàn toàn. Các điểm ảnh thật không nhìn thấy hướng này, nên tiên nghiệm lấp vào đó, và $\lambda$ không có vai trò gì ở đó.

Đó là toàn bộ ý tưởng của một tiên nghiệm. Nó tham gia ở mọi hướng, với trọng số $\lambda$. Ở chỗ dữ liệu mạnh, nó thay đổi ít. Ở chỗ dữ liệu im lặng, nó cho cả đáp án.

<!-- page -->

## Hai đầu của núm vặn

Trong hình, luồng của bạn nằm trên đoạn xám, ở ${{ k4.lost }}$ quãng đường từ vòng tròn rỗng tới tiên nghiệm. $\lambda$ quyết định vị trí đó.

- Cho $\lambda$ tiến về 0, và luồng tiến về vòng tròn rỗng, ${{ k4.foot_pair }}$. Đó là luồng bình phương tối thiểu gần tiên nghiệm nhất. Ở checkpoint 2, tiên nghiệm là gốc toạ độ, và luồng này là luồng pháp tuyến (normal flow).
- Cho $\lambda$ tăng, và luồng tiến về chính tiên nghiệm. Một bộ theo dõi (tracker) với $\lambda$ khổng lồ lặp lại đáp án trước của nó và không nhìn khung hình mới.

Vậy $\lambda$ cho biết tiên nghiệm được tin đến đâu so với dữ liệu. Điểm ảnh nhiễu và một cảnh chuyển động đều thì cần một $\lambda$ lớn. Điểm ảnh sạch và một cảnh thay đổi nhanh thì cần một $\lambda$ nhỏ.

## Hai lỗi cần tránh

- **Bỏ quên tiên nghiệm.** $(A^\top A + \lambda I)\,f = A^\top b$ hãm về phía $(0, 0)$. Với cửa sổ của bạn, nó cho {{ k4.dropped_flow }}, một luồng không có gì dọc theo cạnh: tích vô hướng của nó với ${{ k4.t_pair }}$ bằng 0, trong khi của tiên nghiệm là ${{ k4.along_prior }}$.
- **Quên $\lambda$ trước tiên nghiệm.** Các điểm ảnh giả có trọng số $\lambda$, và nó nhân cả $b$ của chúng. Với $A^\top b + f_0$ ở vế phải, luồng sẽ là {{ k4.once_flow }}.

## Bạn sẽ gặp lại điều này ở đâu

- **Luồng quang học (optical flow) Horn–Schunck** tính một luồng cho mọi điểm ảnh của bức ảnh. Tiên nghiệm của nó cho một điểm ảnh là luồng trung bình của các điểm ảnh xung quanh. Trên một cạnh, tiên nghiệm đó lấp vào hướng dọc theo cạnh, như tiên nghiệm của bạn đã làm, và chuyển động của các góc (corner) lan dọc theo các cạnh nối chúng.
- **Levenberg–Marquardt** khớp tư thế camera, tham số ống kính và các điểm 3D. Tiên nghiệm của nó là ước lượng hiện tại: mỗi bước được hãm về phía "cứ ở yên chỗ cũ", nên một bước xấu không thể đẩy ước lượng đi xa.
- **Hồi quy ridge (ridge regression)** và weight decay trong học máy là phép hãm (damping) của checkpoint 3, với tiên nghiệm bằng 0.

## Ba điều cần nhớ

- Một trọng số $w_i$ nhân số hạng của phương trình $i$ trong cả hai tổng của hệ phương trình chuẩn (normal equations): $A^\top W A\,f = A^\top W b$. Viết thành một hàng đã nhân, đó là hàng ấy nhân với $\sqrt{w_i}$.
- Hãm là thêm các phương trình giả, mỗi ẩn một phương trình, với trọng số $\lambda$. Chúng nói $f = f_0$:

$$
(A^\top W A + \lambda I)\,f = A^\top W b + \lambda\,f_0
$$

- Cả hai đều là bình phương tối thiểu thường trên một hệ đã thay đổi. $\lambda$ cho biết tiên nghiệm được tin đến đâu so với dữ liệu, và ở một hướng mà dữ liệu không nhìn thấy, tiên nghiệm quyết định một mình.

## Nên luyện gì tiếp

- Bài *Lucas–Kanade Flow*: cửa sổ thường, viết bằng code, cho cả một ảnh đầy các điểm. Nó trả lời $(0, 0)$ ở chỗ bạn đã hãm.
- Bài *Harris Corner Response*: cũng ma trận $A^\top A$ đó, đọc như một phép kiểm tra. Nó phân biệt một góc với một cạnh trước khi tính bất kỳ luồng nào.
- Nếu đường thẳng nghiệm ở checkpoint 2 còn khó hình dung, hãy quay lại bài *None, One or a Line of Them*.
- Nếu chính hệ phương trình chuẩn còn làm chậm, hãy quay lại bài *The Line Nobody Is On*.
- Bài *A Fit That Must Not Square*, bài tiếp theo của khối này: bình phương tối thiểu bằng code, và điều gì hỏng khi $A^\top A$ được lập từ các cột gần như song song.
