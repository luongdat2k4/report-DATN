# CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT

Chương này trình bày quá trình xây dựng bốn mô hình U-Net, Attention U-Net, Swin U-Net và ConvLSTM phục vụ mô phỏng kịch bản thời tiết của WeatherTwin AI. Bài toán, dữ liệu ERA5 và thiết lập thực nghiệm chung được trình bày trước, tiếp theo là thiết kế, huấn luyện và đánh giá của từng mô hình. Phần cuối tổng hợp căn cứ so sánh, lựa chọn và đóng gói mô hình, đồng thời phân biệt nội dung đã cài đặt với kết quả thực nghiệm còn cần xác nhận.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Ghép các tệp 0–8 theo thứ tự tên; các mục chính tương ứng 3.1–3.8.
Các bảng được đánh số liên tục 30–39; cập nhật danh mục bảng khi ghép toàn báo cáo.
Đối chiếu ngày 10/12/2026 với cấu hình, mã nguồn và README trong Back_End/ai-training
và Back_End/ai-engine. Bảng thông số mô tả cấu hình hiện có, không phải xác nhận đã chạy.
Bản sao đang biên soạn không có thư mục runs và gói trọng số để xác minh thực nghiệm.
README ghi nhận kiểm tra what-if U-Net ngày 09/12/2026, nhưng chưa kèm tệp kết quả gốc
trong bản sao này; không dùng ghi nhận đó thay kết quả test hay xếp hạng mô hình.
Giữ ghi chú “Cần bổ sung hình” trong bản thảo; chỉ thay bằng hình có nguồn thực tế,
thêm số hình, câu dẫn và chú thích khi hoàn thiện. Các trích dẫn [3], [5], [18]–[21]
dùng danh mục tài liệu tham khảo hiện có. Không đưa ghi chú biên tập vào bản in.
-->
