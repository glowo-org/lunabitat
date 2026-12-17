## Từ bên phải

{% if chain.stated4 == "code" -%}
Trong `M @ X`, tức là `{{ chain.last4 }} @ {{ chain.first4 }} @ X`, thừa số sát điểm là ${{ chain.first4 }}$. Vậy ${{ chain.first4 }}$ tác động trước, dù nó được viết sau.
{%- else -%}
Trong $MX = {{ chain.last4 }}{{ chain.first4 }}X$, thừa số sát điểm là ${{ chain.first4 }}$. Vậy ${{ chain.first4 }}$ tác động trước, dù nó được viết sau.
{%- endif %} Một phép dời hình quay, rồi dịch:

$$
R_{{ chain.first4 }}\,X + t_{{ chain.first4 }} = {{ chain.show.turned_X | tex }} + {{ chain.show.t_first4 | tex }} = {{ chain.show.mid4 | tex }}
$$

Đó là vị trí ở giữa. ${{ chain.last4 }}$ đưa nó đi tiếp từ đó:

$$
R_{{ chain.last4 }} {{ chain.show.mid4 | tex }} + t_{{ chain.last4 }} = {{ chain.show.turned_mid | tex }} + {{ chain.show.t_last4 | tex }} = {{ chain.show.end4 | tex }}
$$

Bạn không cần tích ${{ chain.last4 }}{{ chain.first4 }}$ để làm việc này. Quy tắc $({{ chain.last4 }}{{ chain.first4 }})X = {{ chain.last4 }}({{ chain.first4 }}X)$ cho phép bạn tính một chuỗi từ bên phải, mỗi lần một ma trận nhân một vectơ, và đó là cách rẻ cho một điểm duy nhất. Với một triệu điểm, nhân các ma trận một lần rồi áp một tích đó lên mọi điểm thì rẻ hơn. Bạn có thể đặt dấu ngoặc ở chỗ nào đỡ tốn công nhất. Bạn không được đổi thứ tự các thừa số.

## Cùng điểm đó qua chuỗi kia

Checkpoint 3 đã nối cùng hai phép dời hình theo thứ tự ngược lại, với ${{ chain.first3 }}$ tác động trước: ma trận của nó là ${{ chain.last3 }}{{ chain.first3 }}$. Bạn đã tìm các khối của nó ở đó, và chúng đưa điểm của bạn tới

$$
{{ chain.show.R3 | tex }} {{ chain.X | tex }} + {{ chain.show.t3 | tex }} = {{ chain.show.end3 | tex }}
$$

chứ không phải tới $({{ chain.show.end4 | join(", ") }})$.

![$X$ (rỗng) qua chuỗi của bạn (mũi tên liền) và qua chuỗi của checkpoint 3 (nét đứt): cả điểm dừng ở giữa lẫn điểm cuối đều khác.](figure:chains)

Hai phép dời hình vẫn vậy, và điểm vẫn vậy. Chỉ thứ tự khác, và cả vị trí ở giữa lẫn vị trí cuối cùng đều không giữ nguyên khi đổi chỗ.

<!-- page -->

## Thị giác máy tính nối các ánh xạ ở đâu

**Tư thế camera** (camera pose). OpenCV lưu tư thế của một camera theo chiều từ thế giới tới camera: một phép dời hình đưa một điểm từ toạ độ của thế giới sang toạ độ của camera, $X_1 = R_1 X_w + t_1$. Một camera thứ hai thường chỉ được biết tương đối so với camera thứ nhất, $X_2 = R_{21} X_1 + t_{21}$. Để có thế giới như camera thứ hai nhìn thấy, hãy nhân với bước đầu tiên ở bên phải:

$$
\begin{bmatrix} R_{21} & t_{21} \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{21} R_1 & R_{21}\,t_1 + t_{21} \\ 0 & 1 \end{bmatrix}
$$

Đó chính là checkpoint 3. Visual odometry và SLAM làm việc này cho mỗi khung hình mới: chúng nhân chuyển động kể từ khung hình trước vào bên trái của chuỗi đã có. Nhân nó vào bên phải, hoặc cộng các phần tịnh tiến lại, thì đường đi của camera sai ngay từ khung hình kế tiếp. Code lưu tư thế theo chiều ngược lại, từ camera tới thế giới, thì nhân mỗi chuyển động mới vào bên phải, cũng vì lý do đó: ở đó, chuyển động mới là chuyển động tác động trước lên một điểm của khung hình mới. *Pinhole Camera Projection* viết thêm một thừa số bên trái, $K\,(RX + t)$: ma trận camera $K$ tác động sau cùng, sau tư thế.

**Xoay một bức ảnh.** `cv2.getRotationMatrix2D` là $T(c)\,R\,T(-c)$ với tích đã được tính sẵn, như checkpoint 2 đã cho thấy.

**Quy trình tăng cường dữ liệu.** Bạn viết một quy trình thành một danh sách, `[stretch, rotate, shift]`, và nó chạy từ trái sang phải. Ma trận duy nhất làm hết mọi việc là `shift @ rotate @ stretch`, đọc từ phải sang trái. Các thư viện gộp cả một quy trình thành một ma trận như vậy, vì một lần biến dạng ảnh với một lần nội suy cho hình sắc nét hơn ba lần biến dạng nối tiếp. Ai viết phần gộp đó phải đảo ngược danh sách.

**Điểm viết thành hàng.** *Points as Rows* lưu một bảng điểm, mỗi điểm một hàng, và ở đó chuỗi đọc theo chiều ngược lại: `points @ F.T @ L.T` cho "trước tiên $F$, sau đó $L$". Đó là cùng một quy tắc nhìn từ phía bên kia. Giờ các điểm đứng bên trái, nên ma trận sát chúng cũng ở bên trái.

## Một dòng cần nhớ

$$
(AB)\,x = A\,(Bx)
$$

Trong một tích, thừa số sát vectơ tác động trước. Trước khi nhân hai ánh xạ, hãy nói to xem điểm gặp ánh xạ nào trước, và đặt ánh xạ đó sát điểm.
