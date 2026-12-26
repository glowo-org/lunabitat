## Không ai hỏi lần thứ hai

![Một lượt quét trên hai bản đồ. Bản đồ thứ hai là bản đồ thứ nhất xoay đi nửa vòng. Xanh dương: được giữ. Đỏ: bị mất.](figure:with_and_against)

Hãy nhìn bản đồ thứ hai, và đi theo lượt quét (sweep). Nó gặp điểm ảnh trên cùng của chuỗi (chain) trước tiên. Chưa có điểm kề nào của điểm này được giữ, nên câu trả lời là chưa. Đến cuối chuỗi, lượt quét gặp điểm yếu (weak) nằm cạnh điểm mạnh (strong), và giữ nó lại. Bây giờ thì điểm ảnh phía trên nó sẽ nhận được câu trả lời khác. Nhưng lượt quét đã đi qua điểm đó rồi, và không ai hỏi lần thứ hai.

Vậy một điểm ảnh vừa được giữ chỉ giúp được những điểm kề mà lượt quét chưa đi tới:

![Một điểm ảnh vừa được giữ, và đường đi tới 8 điểm ảnh kề của nó. Xanh dương: lượt quét sẽ hỏi chúng sau. Đỏ: nó đã hỏi chúng trước đó.](figure:eight_neighbours)

Lượt quét chưa đi tới điểm ở bên phải và ba điểm ở hàng dưới. Ở bốn hướng này, nó đi theo được cả chuỗi, dù chuỗi dài bao nhiêu. Bốn hướng còn lại đi **ngược** với lượt quét. Ở các hướng đó, nó chỉ đi theo chuỗi được một bước: từ điểm mạnh sang điểm kề, vì điểm mạnh đã được giữ từ trước khi lượt quét bắt đầu.

## Sang trái không phải lúc nào cũng là đi ngược

Lỗi hay gặp là nghĩ rằng một chuỗi đi sang trái thì luôn bị mất, vì lượt quét đi sang phải. Hãy nhìn mũi tên xanh dương ở góc dưới bên trái. Một bước xuống dưới và sang trái thì không sao: cả hàng dưới đều được quét sau.

## Tiếp theo

Tác giả của chương trình đã xem bản đồ của bạn, và đã có cách trả lời. Nếu một lượt quét không theo được mọi chuỗi, thì hãy quét nhiều lượt hơn, và không phải lượt nào cũng theo cùng một hướng.
