## 1. Giới thiệu

### 1.1. Định nghĩa và tính chất cơ bản

**Bản sao số** (Digital Twin) thể hiện sự liên kết giữa đối tượng thực, mô hình số đại diện và dữ liệu trao đổi giữa hai phía [1]. Trong bài toán thời tiết, trạng thái khí quyển được biểu diễn bằng các đại lượng như nhiệt độ, độ ẩm, lượng mưa, gió và khí áp theo vị trí và thời gian. Dữ liệu khí tượng kết hợp với mô hình tính toán hỗ trợ theo dõi, dự báo và khảo sát kịch bản; Destination Earth là một hướng nghiên cứu bản sao số Trái Đất [2].

Theo luồng dữ liệu [26], mô hình số được cập nhật thủ công; bóng số nhận dữ liệu tự động từ thực tế; bản sao số theo nghĩa chặt chẽ có trao đổi tự động hai chiều.

**Bảng 1.1: Phân loại mô hình số theo luồng dữ liệu**

| Mức | Thực tế → bản số | Bản số → thực tế |
|---|---|---|
| Mô hình số | Thủ công | Không có |
| Bóng số | Tự động | Không có |
| Bản sao số | Tự động | Tự động |

Khí quyển không thể được hệ thống điều khiển trực tiếp, vì vậy nghiên cứu bản sao số Trái Đất nhấn mạnh mô phỏng và hỗ trợ ra quyết định [27]. WeatherTwin AI tiếp cận theo hướng này bằng cách tích hợp dữ liệu khí tượng, bản đồ và mô hình AI cho Việt Nam. Dữ liệu được cập nhật theo chu kỳ, các kịch bản mô phỏng được lưu để xem lại và đối chiếu. Hệ thống chưa đồng bộ liên tục trạng thái mô hình và chưa theo dõi độ trung thực theo thời gian.

**Bảng 1.2: Mức độ hiện thực bản sao số của WeatherTwin AI**

| Thành phần | Trạng thái | Thể hiện |
|---|---|---|
| Đối tượng thật | Có | Thời tiết tại các tỉnh, xã Việt Nam |
| Bản số | Có | Bản đồ, chuỗi số liệu và trường lưới khí tượng |
| Cập nhật dữ liệu | Theo chu kỳ | Tác vụ nền nạp dữ liệu từ Open-Meteo |
| Mô phỏng kịch bản | Có | U-Net mô phỏng kịch bản tùy chọn và đợt không khí lạnh |
| Hỗ trợ quyết định | Có | Cảnh báo, thông báo và kết quả đối chiếu |
| Đồng bộ liên tục trạng thái mô hình | Chưa | Trạng thái ban đầu được dựng cho từng phiên |
| Đo độ trung thực theo thời gian | Chưa | Đánh giá theo phiên hoặc theo đợt |

Kết quả phụ thuộc vào nguồn dữ liệu, mô hình và tham số đầu vào, nên cần đánh giá trước khi nhận định diễn biến thực tế. Việc phân biệt quan trắc, dự báo và mô phỏng theo nguồn, địa điểm, thời gian giúp người dùng đối chiếu kết quả phù hợp.

### 1.2. Ứng dụng và phát triển

Hệ thống hỗ trợ người dùng tra cứu thời tiết, theo dõi dự báo và cảnh báo; đồng thời cho phép khảo sát dữ liệu, điều chỉnh kịch bản và xem lịch sử mô phỏng. Các hướng phát triển tập trung vào chất lượng dữ liệu, đánh giá sai số và cải thiện khả năng tương tác, trình bày kết quả.
