# VOLTGO STATION – Phân tích nhóm B (bản tham khảo AI-1)

## 1. Phạm vi và tích hợp

Chỉ xử lý FR-05 đến FR-10 theo SRS. Chưa có starter-kit; tên thuộc tính `uu_tien`, `thuong`, `_dem_uu_tien`, tên hàm phụ và phần khởi tạo là giả định. Giữ nguyên mã có sẵn của đề khi tích hợp, chỉ điền vị trí # HOAN_THIEN. Không dùng tài liệu này thay phần tự làm AI-0. FR-11 cần đọc ba hàm AI gốc và xác định dạng phiên sạc.

## 2. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Lý do | Phương án loại |
|---|---|---|---|
| FR-05–07 | Hai LinkedQueue, biến đếm ưu tiên | FIFO từng hàng, gọi xe O(1), đảm bảo không bỏ quên hàng thường | list.pop(0) O(n); một hàng FIFO không đáp ứng phân loại |
| FR-06 | deque(maxlen=5) | append tự loại xe cũ nhất, O(1) | list xóa đầu |
| FR-08 | Đệ quy theo bậc, chỉ số bảng | Công thức dùng được cho bảng giá khác, không vòng lặp | hard-code ba bậc; cắt lát bảng mỗi lần |
| FR-09 | list, LinkedQueue, deque | So sánh lấy hết cùng số lượng phần tử | Đo cả khởi tạo làm sai phạm vi |
| FR-10 | Vòng lặp menu và try/except | Tách giao diện và nghiệp vụ, không dừng do dữ liệu sai | Đưa input/print vào module nghiệp vụ |
| FR-11 | Duyệt tuần tự tạo list mới | Giữ thứ tự và không sửa đầu vào | Xóa khi đang duyệt; tra cứu dict/set không cần thiết |

Nhóm A (FR-01–04): sinh viên tự bổ sung lựa chọn cấu trúc, phương án loại, độ phức tạp và lý do sau khi tự triển khai.

## 3. Input/Output và Big-O nhóm B

Gọi n là tổng số xe đang chờ, b là số bậc giá được sử dụng. Giả định mã biển số có độ dài cố định.

| Hàm | Input | Output / lỗi | Thời gian | Bộ nhớ phụ |
|---|---|---|---|---|
| xe_den | biển số str, pin str/int | tuple (loại, biển số); ValueError nếu biển, pin sai hoặc trùng | O(n) | O(n) do to_list |
| goi_xe | không | biển số str hoặc None | O(1) | O(1) |
| so_xe_cho | không | tuple hai số nguyên | O(1) | O(1) |
| roi_hang | biển số str | bool; ValueError nếu biển sai | O(n) | phụ thuộc LinkedQueue tự cài |
| tien_sac | kwh int, bảng giá | int; giá theo từng bậc | O(b) | O(b) ngăn xếp lời gọi |
| do_goi_het | dãy kích thước | list tuple (n, ms_list, ms_linked, ms_deque) | mỗi n: O(n²) list, O(n) LinkedQueue/deque | O(n) |
| main | lựa chọn và dữ liệu từ bàn phím | thông báo, trạng thái mới hoặc lỗi | tùy chức năng | tùy chức năng |

### Điều phối

Chuẩn hóa biển số, kiểm tra pin, kiểm tra trùng cả hai hàng trước khi thêm. Pin <20 vào hàng ưu tiên, pin >=20 vào hàng thường. Khi gọi, nếu có xe thường và hàng ưu tiên rỗng hoặc đã gọi >=3 xe ưu tiên liên tiếp, gọi xe thường và đặt bộ đếm về 0. Nếu không, gọi xe ưu tiên nếu có. Hai hàng rỗng trả None. Cập nhật gan_day chỉ khi gọi thành công. Nếu hàng thường chưa có xe, tiếp tục gọi ưu tiên; bộ đếm vẫn ghi nhận số lượt ưu tiên liên tiếp.

Ví dụ U1–U5, T1–T2: U1, U2, U3, T1, U4, U5, T2. Lịch sử cuối: U3, T1, U4, U5, T2.

### Tính tiền

35 kWh = 10×3500 + 20×4000 + 5×4500 = 137500 đồng. Hàm đệ quy mang số kWh còn lại và chỉ số bậc. Nếu bậc cuối (None) hoặc lượng còn lại nằm trong bậc, tính trực tiếp; nếu không, tính phần hiện tại cộng kết quả lời gọi tiếp theo. CLI chỉ nhận 1–200 kWh; hàm tham khảo hỗ trợ 0 và lượng lớn hơn 200 với bảng hợp lệ. Python có giới hạn độ sâu đệ quy, nên bảng cực nhiều bậc có thể cần xem lại giới hạn môi trường.

### Đo hiệu năng

Dựng sẵn ba cấu trúc ngoài timeit. Mỗi cấu trúc đo một lần (number=1), đơn vị ms, làm tròn một chữ số. Với list, tổng số tham chiếu dồn là n(n−1)/2. Với LinkedQueue và deque, mỗi lần lấy đầu O(1) theo ADT, tổng O(n).

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | 24.4 | Chưa đo | 0.6 |
| 40000 | 94.0 | Chưa đo | 1.2 |
| 80000 | 356.3 | Chưa đo | 2.2 |

Số đo thật của hai cấu trúc chuẩn trong môi trường AI, Python 3.13.5, Linux x86_64, AMD EPYC 9V74, number=1. List tăng 3.85 và 3.79 lần; deque tăng 2.0 và 1.83 lần theo số đã làm tròn. Phải thay bằng số đo trên máy sinh viên khi chạy chức năng 10 với LinkedQueue tự cài. Không có số đo LinkedQueue thật ở đây.

## 4. Kiểm chứng nhóm B

Đã kiểm tra độc lập tiền sạc với 0, 1, 10, 11, 30, 31, 35, 200 kWh và một bảng giá tùy chỉnh; 9 kiểm tra đạt. Đã kiểm tra điều phối 5 xe ưu tiên + 2 xe thường, pin 19/20, trùng xe, pin sai, rời hàng, lịch sử 5 xe và hàng rỗng bằng Queue giả lập (không phải LinkedQueue của bài). Bốn tệp Python biên dịch cú pháp thành công. Chưa chạy CLI tích hợp, test_cong_khai.py hoặc test ẩn.

## 5. FR-11 và việc còn thiếu

Cần mã gốc ai_thong_ke.py để đánh giá ba hàm ai_*; không thể kết luận giữ/sửa/loại bỏ khi chưa đọc mã. Xác định cách truy cập trang_thai của mỗi phiên trước khi viết bo_phien_xong. Duyệt một lần, thêm các phiên chưa xong vào list kết quả; không xóa trực tiếp đầu vào. Thử danh sách rỗng, toàn xong, xen kẽ, trạng thái khác xong; kiểm tra thứ tự và đầu vào không đổi. O(n) thời gian, O(n) bộ nhớ cho kết quả trong trường hợp xấu nhất.

## 6. Phần sinh viên cần tự bổ sung

### FR-01–04 (AI-0)

[Tự trình bày lựa chọn cấu trúc dữ liệu, Big-O, phương án đã loại và kết quả kiểm thử của mã do mình thực hiện.]

### Số đo trên máy sinh viên

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | | | |
| 40000 | | | |
| 80000 | | | |

[Điền phiên bản Python, cấu hình máy, tỷ lệ khi n gấp đôi và nhận xét sau khi đo.]

### Phản biện ba hàm ai_*

[Điền tên hàm gốc, lỗi hoặc tính đúng, độ phức tạp, input thử, kết quả mong đợi và thực tế; quyết định giữ/sửa/loại.]
