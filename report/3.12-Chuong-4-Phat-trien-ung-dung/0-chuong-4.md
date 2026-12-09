# CHƯƠNG 4: PHÁT TRIỂN ỨNG DỤNG

Chương này trình bày kết quả phát triển WeatherTwin AI trên web và ứng dụng Android, từ tổ chức triển khai đến các nhóm chức năng đã hiện thực. Nội dung tập trung vào giao diện sử dụng, luồng xử lý chính và cách tích hợp mô hình vào phiên mô phỏng. Phần cuối tổng hợp các kết quả kiểm thử đã ghi nhận, phạm vi còn cần xác nhận và giới hạn của ứng dụng.

<!-- GHI CHÚ BIÊN TẬP, KHÔNG ĐƯA VÀO BẢN IN:
Thứ tự ghép nội dung:
1. 0-chuong-4.md — tiêu đề và dẫn chương.
2. 1-moi-truong-va-to-chuc-trien-khai.md — 4.1.
3. 2-0-ket-qua-phat-trien.md — 4.2 và bảng phạm vi chức năng.
4. 2-1-tai-khoan-va-ca-nhan-hoa.md — 4.2.1.
5. 2-2-ban-do-du-bao-va-canh-bao.md — 4.2.2.
6. 2-3-mo-phong-va-ket-qua.md — 4.2.3.
7. 2-4-du-lieu-va-quan-tri.md — 4.2.4.
8. 2-5-tro-ly-va-thong-bao.md — 4.2.5.
9. 3-tich-hop-mo-hinh.md — 4.3.
10. 4-kiem-thu-va-danh-gia.md — 4.4.
11. 5-ket-chuong.md — đoạn kết, không đánh số mục riêng.

Định hướng 20–22 trang, có thể điều chỉnh trong khoảng 18–24 trang tính cả ảnh/bảng; cần kiểm tra sau khi dàn trang Word. Bảng 40–43 tiếp sau Bảng 39. Hình 34–57 tiếp tục cách đánh số liên tục hiện có; 34 và 56 là sơ đồ, 22 vị trí còn lại là ảnh giao diện. Mỗi ảnh là một hình riêng, có số và chú thích riêng; không ghép nhiều màn hình thành hình con. Chỉ chọn ảnh đại diện và giữ phần mô tả ngắn để kiểm soát dung lượng chương. Đoạn code 1 chỉ giữ xử lý bảo vệ kết quả phiên.

Các khối “Mô tả ảnh/sơ đồ cần bổ sung” là chỉ dẫn chuẩn bị minh họa, chưa phải ảnh hay bằng chứng kiểm thử. Khi có ảnh, thay khối mô tả bằng ảnh thật và điều chỉnh câu dẫn/chú thích nếu trạng thái khác dự kiến; sơ đồ cần khớp cấu hình thực tế. Chưa có phiên mô phỏng thì giữ vị trí chờ, không dựng dữ liệu hoàn thành hoặc chỉ số đánh giá. Trước khi in, bỏ ghi chú biên tập và kiểm tra các vị trí chờ ảnh.

Thư mục hinh-anh được giữ nguyên. Tên ảnh cũ có số theo cấu trúc trước, chưa được gán tự động vào các hình mới; đối chiếu nội dung trước khi chọn và đổi tên. Nội dung chức năng được rút gọn từ bản thảo đối chiếu mã nguồn ngày 01/12/2026, chưa tái kiểm chứng toàn bộ phiên bản hiện tại. Số liệu kiểm thử được giữ đúng phạm vi báo cáo lịch sử, không phải một lần chạy mới.
-->
