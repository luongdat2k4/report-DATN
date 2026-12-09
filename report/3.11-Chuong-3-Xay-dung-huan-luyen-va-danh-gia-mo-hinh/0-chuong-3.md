# CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT

Trên cơ sở yêu cầu mô phỏng đã phân tích ở Chương 2, chương này trình bày quá trình xây dựng thành phần học máy của WeatherTwin AI. Nội dung bắt đầu từ nguồn dữ liệu ERA5, cách tiền xử lý và tổ chức tập dữ liệu, sau đó trình bày thiết kế bốn mô hình U-Net, Attention U-Net, Swin U-Net và ConvLSTM. Các phần tiếp theo làm rõ thiết lập huấn luyện, phương pháp đánh giá, căn cứ lựa chọn mô hình và cách đóng gói phục vụ tích hợp. Nội dung phân biệt giữa cấu hình đã xây dựng và kết quả thực nghiệm đã được xác nhận; việc đưa mô hình vào ứng dụng được trình bày ở Chương 4.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Ghép các tệp theo thứ tự 0-chuong-3.md, 1-bai-toan-mo-hinh-hoa.md, 2-nguon-du-lieu.md,
3-tien-xu-ly-du-lieu.md, 4-thiet-ke-cac-mo-hinh.md, 5-huan-luyen-mo-hinh.md,
6-phuong-phap-danh-gia.md, 7-ket-qua-va-thao-luan.md, 8-dong-goi-mo-hinh.md, 9-ket-chuong.md.
Các mục tương ứng 3.1–3.9. Bảng mới đánh số 30–36, tiếp sau Bảng 29 của Chương 2.
Đối chiếu cấu hình tại ngày 10/12/2026. Chưa tìm thấy bộ log và kết quả chạy đủ để công bố
độ chính xác, thời gian huấn luyện hoặc mô hình thắng. Không lấy số liệu minh họa làm kết quả.
Đầu mối đối chiếu: Back_End/ai-training/configs, README, quy trình dữ liệu/huấn luyện/đánh giá;
kiến trúc và xử lý trạng thái dùng chung tại Back_End/ai-engine/models_impl.
Các đường dẫn này chỉ phục vụ biên tập; thân chương trình bày giải pháp bằng lời và công thức.
-->
