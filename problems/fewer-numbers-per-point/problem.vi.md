Mỗi điểm ảnh của một bức ảnh màu là ba con số: đỏ, xanh lá và xanh dương. Vậy các điểm ảnh của bức ảnh là một đám điểm trong không gian, mỗi điểm ảnh một điểm.

![Các điểm ảnh của một bức ảnh, vẽ thành các điểm: đỏ, xanh lá và xanh dương là ba cạnh của một khối lập phương. Mỗi điểm được vẽ bằng màu của chính nó.](figure:colour_cloud)

Hãy nhìn đám điểm. Nó không lấp đầy khối lập phương. Nó dài và mảnh: điểm ảnh nào có nhiều đỏ hơn thì phần lớn cũng có nhiều xanh lá và xanh dương hơn, vì ánh sáng và bóng tối làm cả ba số thay đổi cùng nhau. Dọc theo đám điểm, vị trí của một điểm ảnh nói lên rất nhiều về nó. Theo chiều ngang của đám điểm, vị trí đó nói lên rất ít.

Vậy dùng ba con số cho mỗi điểm ảnh là nhiều hơn mức bức ảnh này cần. *Same Map, Other Axes* đã dùng những trục tốt hơn: một trục cho độ sáng và hai trục cho màu. Nhưng các trục đó được định sẵn, dùng chung cho mọi bức ảnh. Ở đây, đám điểm tự chọn các trục của nó.

Mục tiêu của bài này là tìm ra vài hướng mà dọc theo đó các điểm của một đám điểm khác nhau nhiều nhất, và biết chính xác mất đi bao nhiêu khi mỗi điểm chỉ giữ lại các con số của nó dọc theo những hướng ấy. Phương pháp này gọi là **phân tích thành phần chính (principal component analysis)**, viết tắt là PCA.

Bạn cần biết [ma trận hiệp phương sai (covariance matrix)](concept:covariance-and-correlation) của một đám điểm và phương sai (variance) của đám điểm dọc theo một hướng, cả hai như trong *The Shape of a Cloud*. Bạn cũng cần các [vectơ riêng (eigenvector) đơn vị của ma trận đối xứng](concept:spectral-theorem), như trong *Two Stretches at Right Angles*. Bạn gõ các số và vectơ vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Các quy ước sau dùng cho cả bài:

- Trong bảng điểm, mỗi hàng là một điểm. Vectơ là cột, trong câu thì viết là $(x, y)$.
- Mọi trung bình và mọi phương sai đều chia cho $N$, số điểm, không bao giờ chia cho $N - 1$.
- **Vectơ đơn vị (unit vector)** có độ dài 1. Phần tử có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `3/sqrt(34)`, và phân số thì gõ như `5/8`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
