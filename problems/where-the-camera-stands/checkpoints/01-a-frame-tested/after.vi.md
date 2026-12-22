## $M^\top M$ cho biết điều gì

Mỗi phần tử là tích vô hướng của một cột của $M$ với một cột của $M$:

$$
M^\top M = \begin{bmatrix} m_1 \cdot m_1 & m_1 \cdot m_2 \\ m_2 \cdot m_1 & m_2 \cdot m_2 \end{bmatrix} = {{ k1.G | tex }}
$$

với

$$
\begin{aligned} m_1 \cdot m_1 &= {{ k1.work[0] }} \\ m_1 \cdot m_2 &= {{ k1.work[1] }} \\ m_2 \cdot m_2 &= {{ k1.work[2] }} \end{aligned}
$$

Với một phép quay, đây sẽ là ma trận đơn vị. Của bạn thì không, và mỗi phần tử cho biết điều gì đã sai.

Đường chéo chứa bình phương các độ dài. {% if k1.unit[0] %}Cột thứ nhất vẫn có độ dài 1.{% else %}Cột thứ nhất có độ dài ${{ k1.len[0] }}$: nó quá {{ 'dài' if k1.long[0] else 'ngắn' }}.{% endif %} {% if k1.unit[1] %}Cột thứ hai vẫn có độ dài 1.{% else %}Cột thứ hai có độ dài ${{ k1.len[1] }}$: nó quá {{ 'dài' if k1.long[1] else 'ngắn' }}.{% endif %}

Phần tử nằm ngoài đường chéo là $m_1 \cdot m_2$, tức là tích của hai độ dài và cosin của góc giữa hai cột. Nó khác không, nên góc đó không phải góc vuông: nó vào khoảng ${{ k1.angle }}^\circ$, quá {{ 'hẹp' if k1.narrow else 'rộng' }}.

![Lại là hai cột của bạn, cùng với những gì $M^\top M$ biết về chúng: độ dài của mỗi cột, và góc giữa chúng.](figure:drift_read)

Vậy $M^\top M$ không chỉ trả lời có hay không. Nó đo độ trôi: đường chéo cách 1 bao xa, và phần tử còn lại cách 0 bao xa. Một chương trình theo dõi một phép quay thỉnh thoảng chạy phép thử này và sửa ma trận khi các con số lớn lên. *Six Numbers, One Rotation*, một bài sau của khối này, làm việc sửa đó.

## Cột, không phải hàng

Tích còn lại, $M M^\top$, lấy tích vô hướng giữa các **hàng** của $M$:

$$
M\,M^\top = {{ k1.rows | tex }}
$$

Với $M$ của bạn, hai tích này khác nhau. Với một phép quay thật, cả hai đều là ma trận đơn vị, và phần tiếp theo cho thấy vì sao.

## Ma trận chuyển vị dẫn ngược lại

Hãy đọc lại $Q^\top Q = I$, lần này như một câu nói về các ánh xạ: trước tiên là $Q$, rồi $Q^\top$, và mọi vectơ quay về đúng chỗ ban đầu. Vậy $Q^\top$ hoàn tác $Q$. Với một ma trận vuông, điều đó có nghĩa là

$$
Q^{-1} = Q^\top
$$

Trong *Undoing a Warp*, một ma trận nghịch đảo tốn một định thức và một phép chia, còn trong *Same Map, Other Axes* thì tốn cả một lần khử. Với một ma trận trực giao, nó không tốn gì cả: bạn viết các hàng thành các cột. Và vì $Q^\top$ là nghịch đảo, thứ tự ngược lại cũng cho ma trận đơn vị, $Q\,Q^\top = I$: các hàng của một ma trận trực giao cũng trực chuẩn.

Phép thử còn cho thêm một điều nữa. *Points as Rows* có quy tắc $(Ax) \cdot y = x \cdot (A^\top y)$. Thay $y$ bằng $Ay$, ta được $(Ax) \cdot (Ay) = x \cdot (A^\top A\,y)$. Với $Q^\top Q = I$, nó trở thành

$$
(Qx) \cdot (Qy) = x \cdot y
$$

Mọi tích vô hướng giữ nguyên. Vậy độ dài giữ nguyên, và góc giữ nguyên: một ma trận trực giao di chuyển một hình mà không làm nó biến dạng. Đó là lý do phép quay và phép đối xứng gương qua được phép thử, còn một ma trận đã trôi, vốn kéo giãn, thì không.

<!-- page -->

## Phần tử còn thiếu

Viết phần tử còn thiếu của $r_2$ thành $\tfrac{n}{ {{ frame.den }} }$. Cột thứ hai phải vuông góc với cột thứ nhất. Mọi phần tử đều có mẫu ${{ frame.den }}$, nên chỉ cần nhìn các tử số:

$$
{{ k1.hole_eq }} \qquad \text{so} \qquad n = {{ k1.hole_n }}
$$

Phần tử còn thiếu là ${{ k1.hole }}$. Độ dài cũng khớp: ${{ k1.size_eq }}$, tức là ${{ frame.den }}^2$, nên cột có độ dài 1.

Riêng độ dài thì chỉ cho bạn độ lớn của phần tử, chứ không cho dấu của nó. Với ${{ k1.other_sign }}$, cột vẫn có độ dài 1, nhưng tích vô hướng của nó với $r_1$ là ${{ k1.other_dot }}$ chứ không phải 0.

## Cột thứ ba

Nó là tích có hướng của hai cột đầu. Lại lấy các tử số, $({{ k1.n1 | join(", ") }})$ và $({{ k1.n2 | join(", ") }})$:

$$
\begin{aligned} {{ k1.cross_work[0] }} \\ {{ k1.cross_work[1] }} \\ {{ k1.cross_work[2] }} \end{aligned}
$$

Mỗi cột trong hai cột mang một thừa số $\tfrac{1}{ {{ frame.den }} }$, nên tích có hướng mang $\tfrac{1}{ {{ k1.den2 }} }$:

$$
r_3 = \tfrac{1}{ {{ k1.den2 }} } {{ k1.raw | tex }} = {{ k1.r3 | tex }} \qquad R = {{ k1.R | tex }}
$$

Bạn không cần chuẩn hoá $r_3$ thành vectơ đơn vị. Tích có hướng của hai vectơ có độ dài bằng diện tích hình bình hành của chúng, và hai vectơ đơn vị vuông góc với nhau tạo thành một hình vuông diện tích 1. Hãy kiểm tra: ${{ k1.third_size }}$, tức là ${{ frame.den }}^2$, nên độ dài là 1.

![Ba cột của bạn trong không gian: mỗi cột có độ dài 1 và vuông góc với hai cột kia. Mũi tên nét đứt là ứng viên còn lại cho cột thứ ba.](figure:your_frame)

Ứng viên còn lại là

$$
-r_3 = {{ k1.mirror | tex }}
$$

Với nó, ma trận vẫn qua phép thử $Q^\top Q = I$, nên nó là ma trận trực giao. Nhưng nó không phải một phép quay: nó là một phép quay rồi đến một phép đối xứng gương, và nó biến bàn tay phải thành bàn tay trái. Định thức của nó là $-1$, còn của một phép quay là $+1$. Vậy riêng phép thử không nói "phép quay". Nó nói "phép quay hoặc ảnh qua gương", và thứ tự của tích có hướng, hoặc dấu của định thức, phân biệt hai trường hợp đó.

## Sáu số là đủ

Bạn đã điền bốn trong chín phần tử, và lẽ ra còn điền được nhiều hơn: hai cột đầu của một phép quay xác định cột thứ ba. Đó là lý do một số chương trình chỉ lưu hoặc chỉ dự đoán sáu số cho một phép quay, rồi dựng phần còn lại.

## Tiếp theo

Trong thị giác máy tính, một ma trận quay thường là một nửa của một **tư thế (pose)**, thứ cho biết một máy ảnh đứng trong thế giới như thế nào. Checkpoint tiếp theo lấy một tư thế và hỏi máy ảnh ở đâu.
