---
title: Chữ nghiêng
label_S: "Ma trận $S$ của phép trượt dọc trục ${{ slant.axis }}$ làm cho {% if slant.axis == 'x' %}nét chữ từ $(0, 0)$ tới $({{ slant.tip | join(', ') }})$ đứng thẳng, với đầu mút nằm trên trục $y${% else %}đường chân chữ từ $(0, 0)$ tới $({{ slant.tip | join(', ') }})$ nằm ngang, với đầu mút nằm trên trục $x${% endif %} ($x$ hướng sang phải, $y$ {{ words.slant_y }}): điền từng phần tử như khi bạn viết tay"
label_q: "Nơi điểm $({{ slant.point | join(', ') }})$ rơi tới qua phép trượt đó: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Phép quay và phép đối xứng di chuyển tờ giấy, còn phép co giãn làm nó to hơn hay nhỏ hơn: một hình vuông vẫn là hình vuông. Một **phép trượt** (shear) đẩy tờ giấy méo đi, như một cỗ bài bị nghiêng khi bạn đẩy lá trên cùng sang ngang. Chữ in nghiêng (italic) là chữ đứng sau một phép trượt, và chữ viết tay được nắn thẳng bằng một phép trượt trước khi được nhận dạng.

{% if slant.axis == "x" -%}
Một phép trượt **dọc trục $x$** để mọi điểm trên trục $x$ đứng yên. Mọi điểm khác di chuyển song song với trục đó và giữ nguyên $y$. Một điểm có toạ độ $y$ trượt đi một đoạn $k\,y$ theo $x$. Số $k$ là **hệ số trượt** (shear factor), như nhau trên cả mặt phẳng. Ở chỗ $k\,y$ âm, điểm trượt về phía $x$ âm.
{%- else -%}
Một phép trượt **dọc trục $y$** để mọi điểm trên trục $y$ đứng yên. Mọi điểm khác di chuyển song song với trục đó và giữ nguyên $x$. Một điểm có toạ độ $x$ trượt đi một đoạn $k\,x$ theo $y$. Số $k$ là **hệ số trượt** (shear factor), như nhau trên cả mặt phẳng. Ở chỗ $k\,x$ âm, điểm trượt về phía $y$ âm.
{%- endif %}

![Một cỗ bài ba lá trên giấy kẻ ô, bị trượt dọc ${{ slant.axis }}$ với hệ số $k = 1$: mỗi lá trượt đi $k$ lần khoảng cách từ nó tới trục ${{ slant.axis }}$ (mũi tên xanh lá). Các điểm trên trục, dọc theo cạnh {% if slant.axis == 'x' %}dưới{% else %}trái{% endif %}, không di chuyển.](figure:shear_cards)

## Phép trượt của bạn

{% if slant.frame == "paper" -%}
Một trang chữ viết tay nằm trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.
{%- else -%}
Một trang chữ viết tay đã được scan. Toạ độ điểm ảnh của nó có $x$ hướng sang phải và $y$ hướng **xuống**.
{%- endif %}

{% if slant.axis == "x" -%}
Một nét nghiêng của một chữ cái chạy từ gốc toạ độ tới điểm $T = ({{ slant.tip | join(", ") }})$. Để nắn thẳng chữ viết, trang giấy được trượt dọc trục $x$ sao cho nét này trở nên **thẳng đứng**: đầu mút $T$ của nó phải rơi vào trục $y$.
{%- else -%}
Các nét dọc của chữ viết đứng thẳng, nhưng dòng chữ thì không nằm ngang: đường chân chữ (baseline) của nó đi từ gốc toạ độ tới điểm $T = ({{ slant.tip | join(", ") }})$. Để nắn thẳng nó, trang giấy được trượt dọc trục $y$ sao cho đường chân chữ trở nên **nằm ngang**: đầu mút $T$ của nó phải rơi vào trục $x$.
{%- endif %}

![{% if slant.frame == "paper" %}Tờ giấy{% else %}Bản scan{% endif %} của bạn, $y$ {{ words.slant_y }}: {% if slant.axis == "x" %}nét nghiêng{% else %}đường chân chữ dốc, với các nét dọc đứng trên nó,{% endif %} từ gốc toạ độ tới $T$, và điểm $Q$.](figure:your_stroke)

## Nhiệm vụ

1. Viết ma trận $S$ của phép trượt này: ma trận mà $Sx$ là điểm rơi của $x$, với mọi $x$.
2. Phép trượt di chuyển cả trang giấy. Điểm $Q = ({{ slant.point | join(", ") }})$ rơi vào đâu?

## Cần nộp

- $S$, từng phần tử như khi bạn viết tay: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Điểm rơi của $Q$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Mọi phần tử đều là số nguyên hoặc phân số.

## Ghi chú

Hãy tìm hệ số trước. $T$ phải trượt bao xa, và toạ độ nào của nó quyết định nó trượt bao xa? Rồi hỏi xem $e_1$ và $e_2$ đi đâu.
