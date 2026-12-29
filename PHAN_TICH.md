# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | menu phụ 1 hoặc 2 (str) | Từng dòng <mã> \| <giờ> \| <phim> \| <k ghế trống hoặc Hết vé>, cuối in (xếp xong sau <k> lượt) | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. Không sửa lịch gốc khi xem |
| 2. Thêm suất chiếu | mã suất (str), tên phim (str), giờ HH:MM (str), số ghế (str) | Đã thêm suất <MÃ> | Mã suất trống hoặc đã có: <MÃ>; Tên phim không được để trống; Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59; Số ghế phải là số nguyên từ 0 đến 200 |
| 3. Đặt vé | mã suất (str), số vé (str) | Đặt vé thành công. Còn <k> ghế | Số vé phải từ 1 đến 10; Không có suất <MÃ>; Suất <MÃ> chỉ còn <k> ghế (lỗi không đổi số ghế) |
| 4. Thoát | chọn 4 (str) | Tạm biệt! | Lựa chọn ngoài 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo shows = make_shows() gồm 5 suất mẫu S1..S5.
2. Lặp vô hạn: in menu chính, đọc lựa chọn choice (bỏ khoảng trắng).
3. Nếu choice là 1: in menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống), đọc sub. Chọn 1 gọi sort_shows(shows, gio); chọn 2 gọi sort_shows(shows, ghe); khác 1-2 in Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. và quay lại menu chính. Nếu hợp lệ, in từng suất (0 ghế in Hết vé) và dòng (xếp xong sau <k> lượt).
4. Nếu choice là 2: đọc mã suất, tên phim, giờ chiếu, số ghế; gọi add_show; in Đã thêm suất <MÃ>.
5. Nếu choice là 3: đọc mã suất, số vé; gọi book; in Đặt vé thành công. Còn <k> ghế.
6. Nếu choice là 4: in Tạm biệt! và thoát vòng lặp.
7. Bắt ValueError ở mọi thao tác và in Lỗi: <thông báo>.

## 3. Hàm so sánh cho hai cách xếp

Hàm comes_before(a, b, mode) trả True nếu suất a đứng trước suất b:
- mode == gio: so sánh (a[2], a[0]) < (b[2], b[0]), tức giờ chiếu HH:MM tăng dần; nếu cùng giờ thì mã suất tăng dần.
- mode == ghe: so sánh (-a[3], a[0]) < (-b[3], b[0]), tức số ghế trống giảm dần (đổi dấu để dùng phép <); nếu cùng số ghế thì mã suất tăng dần (ví dụ S1 và S5 cùng 42 ghế thì S1 trước).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Giải thuật từng bước:
- B1: Nếu shows rỗng thì trả về ([], 0).
- B2: Chép bản mới result = [show[:] for show in shows] để không sửa lịch gốc; đặt passes = 0, n = len(result).
- B3: Lặp i từ 0 đến n - 1: tăng passes += 1, đặt swapped = False.
- B4: Lặp j từ 0 đến n - 2 - i: nếu comes_before(result[j + 1], result[j], mode) thì đổi chỗ result[j] và result[j + 1], đặt swapped = True.
- B5: Nếu not swapped thì dừng vòng ngoài ngay (cờ dừng sớm).
- B6: Trả về (result, passes).

Lưu đồ:
Bắt đầu -> shows rỗng? -> (Có) trả ([], 0)
  | (Không)
chép result; passes = 0
  v
Lặp i = 0 .. n-1:
  passes += 1; swapped = False
  Lặp j = 0 .. n-2-i:
    nếu comes_before(result[j+1], result[j]): đổi chỗ, swapped = True
  swapped == False? -> (Có) thoát vòng lặp
  v
Trả (result, passes)

Chạy tay xếp theo giờ trên 5 suất mẫu:
Ban đầu: [S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)].

| Lượt | List sau lượt | Cờ swapped |
|---|---|---|
| Lượt 1 (j: 0..3) | [S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)] | True |
| Lượt 2 (j: 0..2) | [S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)] | True |
| Lượt 3 (j: 0..1) | [S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)] | False (dừng) |

Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy:
Ở lượt 2 vẫn có phép đổi chỗ (S3 và S4), nên thuật toán chưa biết được toàn bộ các cặp còn lại đã đúng thứ tự hay chưa. Phải chạy thêm lượt 3 để kiểm tra không còn cặp kề nào ngược thứ tự (swapped giữ nguyên False) thì mới chắc chắn danh sách đã xếp xong và dừng sớm (nên tổng là 3 lượt).
