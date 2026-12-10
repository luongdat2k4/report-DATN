# CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT

Chương này trình bày quá trình chuẩn bị dữ liệu ERA5, xây dựng và huấn luyện bốn mô hình U-Net, Attention U-Net, Swin U-Net và ConvLSTM cho WeatherTwin AI. Nội dung tập trung vào cách thực hiện, đầu ra của từng mô hình và đánh giá sơ bộ trước khi tích hợp vào ứng dụng.

<!-- Ghi chú biên tập: Ghép các tệp 0–8 theo thứ tự, giữ cấu trúc đề cương.
Các khối “Ảnh cần chèn” là hướng dẫn bổ sung hình,
không đưa nguyên khối vào bản in. Khi có ảnh, thêm câu dẫn và caption đánh số
liên tục theo toàn báo cáo. Bảng chương này giữ số 30–33.
Kho dữ liệu 2018–2024 và tình trạng đã huấn luyện được ghi nhận trong hồ sơ
bàn giao; ảnh, log và số liệu chi tiết cần lấy từ lần chạy gốc. -->
