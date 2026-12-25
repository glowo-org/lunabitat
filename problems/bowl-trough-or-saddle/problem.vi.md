Một bộ theo dõi (tracker) bám theo một cửa sổ nhỏ của ảnh từ khung hình này sang khung hình khác. Để tìm lại cửa sổ, nó thử các **phép dịch (shift)**. Nó dời cửa sổ đi $d = (u, v)$, so từng điểm ảnh với giá trị trước đó, rồi cộng bình phương của các chênh lệch. Tổng đó là **sai số khớp (matching error)** $E(d)$. Không dịch thì không có sai số, và bộ theo dõi chỉ tìm lại được cửa sổ nếu mọi phép dịch khác đều gây ra sai số.

Với các phép dịch nhỏ, sai số gần như bằng đúng một tích:

$$
E(d) = d^\top M\, d
$$

Bài này coi công thức đó là chính xác. Ở đây $M$ là [tensor cấu trúc (structure tensor)](concept:structure-tensor) của cửa sổ, một ma trận đối xứng (symmetric matrix) có hai hàng và hai cột. Vậy $E$ là một mặt cong nằm trên mặt phẳng các phép dịch: tại mỗi phép dịch $d$, nó có độ cao $E(d)$.

![Ba mặt cong thuộc loại này. Cái bát (bowl) đi lên theo mọi hướng. Cái máng (trough) giữ nguyên độ cao 0 dọc theo một đường thẳng. Yên ngựa (saddle) đi lên theo một hướng và đi xuống theo một hướng khác.](figure:three_surfaces)

Hình dạng này cho biết cửa sổ dễ bám theo đến đâu. Trên cái bát, như ở một góc (corner), phép dịch nào cũng gây ra sai số, nên bộ theo dõi tìm lại được cửa sổ. Dọc theo đáy của cái máng, như trên một cạnh (edge), cửa sổ trượt đi mà không có gì thay đổi. Yên ngựa thì đến từ những mặt cong khác trong thị giác máy tính.

Nhưng $M$ chỉ là bốn con số, và nhìn vào chúng thì chưa thấy được mặt cong nào. Mục tiêu của bài này là nhìn ra mặt cong từ ma trận: nó là hình nào trong ba hình, dốc đến đâu, và dốc theo hướng nào. Khi đó, một quy tắc của bộ phát hiện (detector) như "giữ các góc, bỏ các cạnh" nói về một mặt cong mà bạn hình dung được.

Bạn cần biết các trị riêng (eigenvalue) và các [vectơ riêng đơn vị của ma trận đối xứng](concept:spectral-theorem), như trong *Two Stretches at Right Angles*. Bạn tính bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Vectơ là cột. Phép dịch $d = (u, v)$ dời cửa sổ $u$ điểm ảnh sang phải và $v$ điểm ảnh xuống dưới, nên trong các hình vẽ, $v$ hướng xuống. Gõ căn bậc hai là `sqrt(34)` và phân số là `3/4`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
