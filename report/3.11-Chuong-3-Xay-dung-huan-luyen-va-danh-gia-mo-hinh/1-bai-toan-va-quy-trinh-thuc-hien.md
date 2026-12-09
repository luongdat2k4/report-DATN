## 3.1. Bài toán và quy trình thực hiện

### 3.1.1. Mục tiêu, đầu vào và đầu ra

WeatherTwin AI sử dụng mô hình học từ dữ liệu lịch sử để khảo sát các kịch bản what-if: thay đổi một số điều kiện thời tiết ban đầu và theo dõi diễn biến tiếp theo. Người dùng xác định vùng, thời điểm, thời lượng và mức điều chỉnh nhiệt độ, độ ẩm, gió, khí áp, mưa hoặc mây. Mô hình đảm nhiệm phần mô phỏng của hệ thống; dữ liệu dự báo thông thường trên bản đồ và tại địa điểm được cung cấp bởi Open-Meteo.

Bài toán được tổ chức dưới dạng dự đoán trạng thái khí tượng trên lưới sau mỗi sáu giờ. Đầu vào gồm hai trạng thái liên tiếp tại thời điểm trước đó sáu giờ và thời điểm hiện tại, dữ liệu tĩnh cùng đặc trưng chu kỳ thời gian. Đầu ra là phần thay đổi của các biến khí tượng để tạo trạng thái kế tiếp. Cách học phần thay đổi, gọi là học phần dư, hướng mô hình vào sự biến thiên so với trạng thái hiện tại thay vì dự đoán trực tiếp toàn bộ giá trị trạng thái.

Với cấu hình bề mặt, mỗi trạng thái có bảy biến: nhiệt độ, điểm sương, hai thành phần gió, khí áp, mưa và lượng mây. Hai trạng thái được ghép với hai kênh tĩnh và bốn đặc trưng thời gian thành 20 kênh đầu vào; đầu ra có bảy kênh phần dư. Khi sử dụng thêm năm biến tại mỗi mực 850 và 500 hPa, số biến trạng thái là 17, tương ứng 40 kênh đầu vào và 17 kênh đầu ra. Danh sách biến thực tế phải được giữ nguyên giữa kho dữ liệu, huấn luyện và suy luận.

Quy trình xây dựng mô hình bắt đầu từ thu thập ERA5, tiền xử lý và chia tập theo thời gian, sau đó cài đặt bốn kiến trúc, huấn luyện, đánh giá và xuất gói mô hình. Tập train phục vụ học và tính thống kê; validation phục vụ chọn cấu hình, trọng số; test dùng cho báo cáo chất lượng cuối cùng.

> **Cần bổ sung hình — Quy trình xây dựng mô hình:** ERA5 → tiền xử lý, chia tập → bốn kiến trúc → huấn luyện → đánh giá, lựa chọn → đóng gói. Thể hiện riêng vai trò train, validation và test.

### 3.1.2. Mô phỏng nhiều bước và kịch bản what-if

Sau mỗi lần dự đoán, phần dư được hoàn nguyên theo thang biến thiên và kết hợp với trạng thái hiện tại. Trạng thái mới cùng trạng thái gần nhất trở thành đầu vào cho lần dự đoán tiếp theo. Quá trình này gọi là rollout. Chẳng hạn, dữ liệu lúc 00 giờ và 06 giờ tạo dự đoán 12 giờ; dữ liệu 06 giờ và dự đoán 12 giờ tiếp tục tạo dự đoán 18 giờ. Mười hai bước tương ứng 72 giờ, còn 28 bước tương ứng 168 giờ.

Sau mỗi bước, hệ thống áp các giới hạn biểu diễn: mưa không âm, điểm sương không vượt nhiệt độ và các đại lượng phần trăm nằm trong khoảng hợp lệ. Các giới hạn này giúp tránh giá trị không sử dụng được, nhưng không bảo đảm dự đoán đúng về động lực khí quyển. Tần suất chạm giới hạn vì vậy cũng cần được theo dõi khi đánh giá chuỗi dài.

Mỗi kịch bản được tổ chức thành hai chuỗi xuất phát từ cùng điều kiện nền: chuỗi đối chứng không điều chỉnh và chuỗi có điều chỉnh. Chênh lệch giữa hai chuỗi mô hình được kết hợp với dự báo nền tại địa điểm để biểu diễn ảnh hưởng tương đối của kịch bản. Chuỗi đối chứng trong cơ chế này là một lượt chạy mô hình không điều chỉnh, khác với persistence dùng để chấm chất lượng dự đoán lịch sử. Trường hợp không điều chỉnh được thiết kế để kết quả trả về trùng với dự báo nền.

Hai chế độ áp điều chỉnh gồm:

- **SHOCK — điều chỉnh một lần:** áp thay đổi vào trạng thái ban đầu, sau đó để mô hình tiếp tục tiến triển. Mục tiêu là khảo sát diễn biến từ điều kiện đầu đã thay đổi.
- **SUSTAINED — duy trì điều chỉnh:** sau mỗi bước sáu giờ, các biến bề mặt được điều chỉnh được kéo về giá trị của chuỗi đối chứng cộng mức thay đổi, theo phân bố không gian của kịch bản. Mục tiêu là khảo sát trường hợp điều kiện được duy trì trong suốt thời lượng mô phỏng.

Độ chênh tại địa điểm trong chế độ SUSTAINED chịu ảnh hưởng trực tiếp của quy tắc duy trì, vì vậy không thể dùng riêng kết quả này để khẳng định mô hình đã học được phản ứng khí tượng chính xác. Các mốc một giờ phục vụ hiển thị được nội suy từ bước sáu giờ; chúng không phải các dự đoán độc lập ở độ phân giải thời gian một giờ.

> **Cần bổ sung hình — Quy trình chạy kịch bản what-if:** điều kiện đầu tách thành chuỗi đối chứng và chuỗi có điều chỉnh → rollout sáu giờ → lấy chênh lệch → kết hợp với dự báo nền. Đánh dấu vị trí áp thay đổi một lần và vị trí duy trì điều chỉnh sau mỗi bước.
