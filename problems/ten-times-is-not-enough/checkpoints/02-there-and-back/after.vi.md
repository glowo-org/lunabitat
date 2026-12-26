## Mỗi lần đổi giữa xuôi và ngược tốn một lượt quét

Hãy nhìn một chuỗi (chain) đi lên, xuống, lên, xuống, như một hàng răng cưa:

![Một hàng răng cưa. Xanh dương: được giữ ở lượt quét xuôi. Cam: được giữ ở lượt quét ngược. Con số cho biết đó là lượt thứ mấy.](figure:row_of_teeth)

Một bước đi lên cần một lượt quét ngược (backward), và một bước đi xuống cần một lượt quét xuôi (forward). Vậy sau mỗi bước, chuỗi phải đợi lượt quét (sweep) tiếp theo. Lượt thứ nhất giữ lại hai điểm ảnh, vì điểm mạnh (strong) đã được giữ ngay từ đầu. Mỗi lượt sau đó chỉ giữ thêm được một điểm. Bản đồ này có 11 điểm yếu (weak), và nó cần 10 lượt quét.

Nối bốn hàng như vậy ở hai đầu, và bản đồ cần 40 lượt:

![Hai chuỗi dài. Đỏ: những gì chương trình quét 12 lượt làm mất.](figure:long_and_toothed)

Lỗi hay gặp là làm cho chuỗi dài hết mức. Các cột có 77 điểm yếu, còn các hàng răng cưa chỉ có 50. Nhưng một cột đi theo một hướng từ đầu đến cuối, và một lượt quét theo được hết cả cột. Vì vậy các cột chỉ cần 7 lượt quét. Riêng độ dài thì không tốn gì. Thứ làm tốn một lượt quét là mỗi lần đổi giữa những bước cần quét xuôi và những bước cần quét ngược.

Bạn đã cho máy tìm ra bản đồ của mình? Hãy lần theo các con số, từ điểm mạnh đến điểm cuối cùng. Chuỗi đó cũng đổi giữa xuôi và ngược hết lần này đến lần khác.

Một bản đồ ngẫu nhiên gần như không bao giờ có một chuỗi như thế: một nửa trong 10 000 bản đồ của tác giả cần không quá 2 lượt quét, và không bản đồ nào cần hơn 12. Vậy lần thử đó không nói gì về những chuỗi như thế này.

## Dừng khi không còn gì thay đổi

Một con số lớn hơn cũng không sửa được chương trình. Một bức ảnh $1000 \times 1000$ điểm ảnh có đủ chỗ cho những hàng răng cưa cần hơn 300 000 lượt quét. Mười lần là chưa đủ, và không có con số cố định nào khác đủ cho mọi bức ảnh.

Một chương trình đúng thì để bức ảnh quyết định: nó quét tiếp cho đến khi cả một lượt không giữ thêm được gì. Khi đó, không điểm yếu nào còn lại có điểm kề đã được giữ, nên quét thêm một lượt nữa cũng không thay đổi gì.

Học tăng cường (reinforcement learning) cũng có những lượt quét như vậy. **Lặp giá trị (value iteration)** tìm xem mỗi vị trí trong một mê cung tốt đến đâu, bằng cách đi qua tất cả các vị trí hết lần này đến lần khác. Một vị trí ở xa đích có thể phải sau nhiều lượt mới biết đến đích. Vì vậy người ta thường không định trước số lượt, mà dừng khi một lượt quét gần như không thay đổi gì.

## Tiếp theo

Một chương trình như vậy đúng trên mọi bản đồ, nhưng khi có nhiều lần đổi giữa xuôi và ngược thì nó trở nên chậm. Trong *Canny Edges*, bài nên luyện tiếp theo, một bức ảnh có tới một triệu điểm ảnh, và bạn cần một cách đi theo chuỗi mà không phải quét qua tất cả các điểm đó.
