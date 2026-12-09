### 4.2.2. Bản đồ, dự báo và cảnh báo thời tiết

Bản đồ là không gian tra cứu chính, kết hợp dữ liệu thời tiết với ranh giới hành chính, địa điểm và thời gian. Trên web, người dùng tìm vị trí, chọn lớp, xem chú giải và mở thông tin của tỉnh hoặc xã. Ngoài các lớp thời tiết, giao diện có nội dung chuyên đề về không khí, biển, bão và lũ. App sử dụng MapLibre native với sáu lớp chọn chính gồm nhiệt độ, mưa, gió, mây, dông và tia cực tím; thông tin chi tiết được mở trong bảng trượt để dành diện tích cho bản đồ.

Máy chủ cung cấp địa giới GeoJSON, giá trị thời tiết, đơn vị và cấu hình thang màu. Dữ liệu được tổ chức trên lưới điểm trong vùng; xã được liên kết với điểm gần tâm xã để phục vụ tra cứu. Hai giao diện duy trì đồng thời lớp, thời điểm và địa điểm đang chọn. Hình 39 minh họa các thành phần của bản đồ thời tiết trên web.

> **Mô tả ảnh cần bổ sung — Hình 39:** Chụp riêng bản đồ web với lớp nhiệt độ hoặc mưa, chú giải, thanh thời gian và thông tin một địa điểm. Chọn phạm vi vừa đủ để đọc rõ các thành phần.

*Hình 39: Giao diện bản đồ thời tiết trên web*

Hình 40 minh họa giao diện bản đồ thời tiết trên app.

> **Mô tả ảnh cần bổ sung — Hình 40:** Chụp riêng bản đồ app với tên lớp, chú giải và bảng chi tiết địa điểm. Ưu tiên cùng địa điểm hoặc cùng lớp với ảnh web để dễ đối chiếu.

*Hình 40: Giao diện bản đồ thời tiết trên app*

Trên web, lớp bản đồ nhiệt dùng nội suy khoảng cách có trọng số để chuyển giá trị tại điểm lưới thành trường màu. Hàm `makeInterpolator` ưu tiên lấy trực tiếp giá trị tại điểm mẫu, kết hợp các điểm lân cận trong bán kính và dùng điểm gần nhất khi không có mẫu phù hợp. Lớp màu được cắt theo ranh giới và dựng theo từng phần; ứng dụng giữ lớp trước trong lúc xử lý lớp mới để hạn chế nhấp nháy. Trên app, dữ liệu được giữ theo lớp và mốc thời gian, các yêu cầu trùng đang chờ được gom lại để giảm tải lặp. Nội suy và chuyển tiếp màu phục vụ hiển thị, độ chi tiết vẫn phụ thuộc mật độ cùng chất lượng dữ liệu nguồn.

Chức năng dự báo cung cấp tổng quan, chuỗi giờ, danh sách ngày và các thẻ chỉ số. Web cho phép tìm địa điểm; app ưu tiên GPS để lấy dự báo tại vị trí hiện tại. Khi tải trên app, dự báo giờ và ngày được lấy song song, phần đối chiếu được tải sau; lỗi đối chiếu không làm mất thông tin chính đã nhận. Dữ liệu dự báo thông thường lấy từ Open-Meteo, còn mô hình AI được sử dụng trong chức năng mô phỏng kịch bản.

Hình 41 thể hiện thông tin tổng quan và chuỗi dự báo trên web.

> **Mô tả ảnh cần bổ sung — Hình 41:** Chụp riêng trang dự báo web có tên địa điểm, tổng quan, chuỗi giờ và phần danh sách ngày trong khung nhìn. Giữ giá trị, đơn vị và thời điểm cập nhật; không thu nhỏ toàn bộ trang cuộn dài.

*Hình 41: Giao diện dự báo theo vị trí trên web*

Hình 42 minh họa giao diện thông tin dự báo trên app.

> **Mô tả ảnh cần bổ sung — Hình 42:** Chụp riêng màn hình dự báo hoặc chi tiết một ngày trên app. Giữ tên địa điểm, các chỉ số, đơn vị và thời gian để người đọc hiểu ngữ cảnh.

*Hình 42: Giao diện thông tin dự báo trên app*

Backend áp dụng khoảng làm mới theo loại địa điểm để hạn chế truy vấn nguồn ngoài lặp lại. Khi nguồn cập nhật gián đoạn, dịch vụ có thể trả dữ liệu đã lưu kèm dấu hiệu dữ liệu cũ; nếu chưa có dữ liệu thì trả trạng thái rỗng. Phần đối chiếu ghép dữ liệu hôm qua và hôm nay theo ngày địa phương, tính chênh lệch từng chỉ số để mô tả tăng, giảm hoặc ít thay đổi. Nội dung này giúp nhận biết biến động giữa hai ngày, không dùng để kết luận sai số dự báo của cùng một thời điểm.

Cảnh báo được xác định từ chuỗi dự báo và các nguồn chuyên đề. Bộ luật xét ngưỡng, khoảng hiệu lực và thời lượng ảnh hưởng theo từng hiện tượng: nhiệt độ dựa vào thống kê ngày, mưa lớn xét cửa sổ trượt, còn biển, bão và lũ có dữ liệu chuyên biệt. Mỗi cảnh báo trả về loại, mức độ, vùng, thời gian và thông tin giải thích. Việc diễn giải thời gian có xét ý nghĩa của đại lượng, chẳng hạn lượng mưa tại một mốc biểu diễn khoảng giờ đã tích lũy.

Web kết hợp cảnh báo với địa điểm yêu thích và giờ đi lại. Trên app, người dùng lọc theo thời gian, mức độ rồi mở chi tiết từng vùng. Danh sách và biểu tượng bản đồ dùng chung tập cảnh báo sau lọc, giúp hai cách xem nhất quán. Hình 43 minh họa luồng thu hẹp và đọc cảnh báo trên app.

> **Mô tả ảnh cần bổ sung — Hình 43:** Chụp một màn hình danh sách cảnh báo trên app có bộ lọc thời gian, mức độ và nội dung một vùng. Giữ hiện tượng, mức độ và thời gian hiệu lực đủ rõ. Nếu chưa có cảnh báo, giữ vị trí chờ hoặc chụp đúng trạng thái rỗng rồi điều chỉnh chú thích; không dựng số liệu.

*Hình 43: Giao diện lọc và xem cảnh báo thời tiết trên app*
