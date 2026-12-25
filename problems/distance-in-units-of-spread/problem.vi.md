Một bộ theo dõi (tracker) bám theo một người trong suốt đoạn video. Trước mỗi khung hình mới, nó dự đoán người đó sẽ ở đâu: một vị trí $\mu$ trong ảnh. Nó không bao giờ chắc chắn, nên nó còn giữ một đám điểm quanh $\mu$: những vị trí mà người đó có thể ở. *The Shape of a Cloud* đã gói một đám điểm như vậy vào một ma trận hiệp phương sai (covariance matrix) $C$, và vẽ nó thành một hình elip. Người đang đi bộ giữ hướng đều hơn giữ tốc độ, nên đám điểm dài dọc theo hướng đi và hẹp theo chiều ngang.

![Vị trí dự đoán $\mu$ và đám điểm gồm những vị trí mà người đó có thể ở, cùng hình elip của nó (xanh lá). Bộ phát hiện tìm thấy hai người, ở $a$ và ở $b$. Đường tròn nét đứt quanh $\mu$ đi qua $a$.](figure:which_one)

Rồi khung hình tới, và bộ phát hiện (detector) tìm thấy hai người. Ai là người đang được theo dõi? Quy tắc đơn giản là chọn người gần $\mu$ nhất, tính bằng điểm ảnh. Hãy nhìn hình: đó là $a$, nằm trên đường tròn, còn $b$ nằm ngoài đường tròn. Nhưng $a$ nằm lệch về phía hẹp của đám điểm, nơi bộ theo dõi gần như không nghĩ sẽ có ai. Còn $b$ nằm xa ra dọc theo đám điểm, nơi lệch đi chừng ấy là chuyện thường.

Một cái thước đo bằng điểm ảnh coi mọi hướng như nhau. Đám điểm thì trải rộng theo hướng này và hẹp theo hướng khác. Mục tiêu của bài này là một khoảng cách biết đám điểm trải ra thế nào: đơn vị của nó là chính đám điểm, nên "xa" nghĩa là xa đối với đám điểm này. Các bộ theo dõi như DeepSORT dùng nó để loại những người được phát hiện ở quá xa.

Bạn cần biết ma trận hiệp phương sai của một đám điểm, các [hướng chính (principal direction)](concept:principal-direction) và hình elip của nó, như trong *The Shape of a Cloud*, [nghịch đảo (inverse)](concept:matrix-inverse) của một ma trận hai hàng hai cột, và các trị riêng (eigenvalue) cùng các [vectơ riêng (eigenvector) đơn vị của ma trận đối xứng](concept:spectral-theorem), như trong *Two Stretches at Right Angles*. Bạn tính bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Các quy ước sau dùng cho cả bài:

- Một vị trí là $(x, y)$, tính bằng điểm ảnh từ tâm của ảnh: $x$ hướng sang phải và $y$ hướng **xuống**. Vectơ là cột.
- Gõ phân số như `47/12` và căn bậc hai như `sqrt(13)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
