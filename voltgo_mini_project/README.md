# VoltGo Station – bộ tệp theo SRS (bản tích hợp chưa hoàn tất)

Đây không phải starter-kit chính thức. Chưa có ZIP do giảng viên cung cấp; chỉ có SRS. Bốn module AI-1 là bản tham khảo đã tạo trước đó. Tệp AI-0, ai_thong_ke.py và test_cong_khai.py chỉ giữ chỗ, không có mã thực hiện hoặc test giả. Không nộp hoặc tuyên bố chạy đủ test khi chưa hoàn thiện.

## Cách tích hợp

1. Lấy `starter-kit_voltgo_mini_project.zip` từ hệ thống học tập, giải nén. Dùng nguyên cấu trúc và các hàm có sẵn của bản gốc. Cấu trúc thư mục trong gói này là lựa chọn theo SRS, chưa xác nhận với starter-kit.
2. Tự làm `ctdl.py`, `lich_sac.py`, `test_cua_toi.py` theo AI-0. Thay các tệp giữ chỗ bằng bản gốc tương ứng và công việc của bạn.
3. Với `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, đối chiếu bản gốc, chỉ chuyển phần mã phù hợp vào các vị trí `# HOAN_THIEN`. Không ghi đè các hàm có sẵn. Tên thuộc tính hàng đợi và bộ đếm trong bản tham khảo là giả định.
4. Thay `ai_thong_ke.py`, `test_cong_khai.py` bằng tệp chính thức. Đọc ba hàm ai_* và xác định kiểu phiên sạc để phản biện và cài FR-11.
5. Trong `voltgo_station`, chạy `python main.py`, chọn 10 để đo, sau đó chạy `python -m pytest -q`. Chỉ ghi kết quả thật trên máy của bạn. Trước khi tích hợp, main.py chưa chạy được do thiếu lớp nhóm A, pytest chưa có bài kiểm tra.
6. Bổ sung PHAN_TICH.md, NHAT_KY_AI.md (link chat thật, quyết định giữ/sửa/loại, số liệu và kiểm thử thật). Không nộp nguyên tài liệu tham khảo như bài tự làm.
7. Tạo kho `[Tên Lớp]_IT301_MiniProject01`, đưa thư mục hoàn thiện lên GitHub, không đưa cache lên.

## Phạm vi xác minh

Bốn module AI-1 được kiểm tra cú pháp trong lần đóng gói này. Các số liệu đã ghi trong PHAN_TICH.md là số liệu tham khảo từ lần trước, không phải kết quả đo trên máy sinh viên. Không có xác nhận bộ test công khai hoặc CLI tích hợp.
