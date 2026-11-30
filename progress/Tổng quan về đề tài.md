Đề tài: Xây dựng ứng dụng web Digital Twin sử dụng AI đa mô thức để dự báo và mô phỏng thời tiết theo thời gian thực. 

Giới thiệu tổng quan: 

- Lý do chọn đề tài: Biến đổi khí hậu đang diễn ra rất phức tạp, các hiện tượng thiên tai bất thường xảy ra đột ngột hơn, nhiều hơn nên việc cập nhật thông tin cho người dân sẽ chậm hơn . Ngoài ra khí tượng là ngành khoa học mà chịu ảnh hưởng của yếu tố “Hiệu ứng cánh bướm” rất lớn, chỉ một sơ suất nhỏ cũng có thể gây lên sự sai lệch về dự đoán \-\> cần xây dựng một hệ thống giúp các nhà nghiên cứu khí tượng có thể mô phỏng dự đoán thời tiết trực quan thông qua dữ liệu thu thập vệ tinh, các thông số thu thập từ các trạm, các thông số điều chỉnh để đưa ra được những dự đoán khớp với thời gian thực nhất.

Mục tiêu của dự án:

- Xây dựng một hệ thống web app thời gian thực sử dụng model AI tự huấn luyện mô phỏng trực quan các bản đồ thời tiết bằng digital twin (nhiệt độ, gió, lượng mưa, chất lượng không khí) thông qua các chỉ số được thu thập từ các trạm khí tượng, các thông số được nhà nghiên cứu tự thiết lập để đưa ra các dự đoán các trường hợp có thể xảy  ra trong 24h tiếp theo.  
- Dự báo thời tiết của Việt Nam và các tỉnh thành Việt Nam theo thời gian thực và trong 10 ngày tiếp theo.  
- Huấn luyện model AI phục vụ giao tiếp, thiết lập thông số và đưa ra các dự đoán cho nhà nghiên cứu.

Đối tượng sử dụng:

- Những nhà nghiên cứu khí tượng muốn dự đoán các hiện tượng thời tiết, các trường hợp có thể xảy ra trong tương lai.  
- Người dùng app/web có thể theo dõi dự báo thời tiết.

Các tính năng dự kiến:

- Model AI sử dụng kỹ thuật Transformer để học dữ liệu thu thập từ ảnh vệ tinh từ đó tạo ra mô phỏng về thời tiết dựa trên các chỉ số đã có.  
- Model AI chatbox để giao tiếp, thiết lập chỉ số thời tiết, đưa ra các dự đoán.  
- Theo dõi thời tiết của cả nước trong thời gian thực, xem được bản đồ mô phỏng dự đoán của các thông số như nhiệt độ, thời tiết, lượng mưa, gió, chất lượng không khí trong 24h tiếp theo và theo dõi được các chỉ số dự báo trong 10 ngày tiếp theo.

Công nghệ sử dụng:

- Huấn luyện model AI đa mô thức sử dụng kỹ thuật Transformer.  
- Hệ thống web sử dụng Java Spring Boot và Vue 3  
- App mobile sử dụng Flutter (nếu có khó khăn trong vấn đề vận hành có thể chuyển sang dùng native là objective C và java)

 Mô tả luồng hoạt động của hệ thống:  
1\. Luồng Thu thập và Tiền xử lý dữ liệu (Data Ingestion)  
Đây là bước đầu vào, đảm bảo hệ thống có dữ liệu theo thời gian thực để tạo ra bản sao kỹ thuật số (Digital Twin).  
Nguồn dữ liệu: Hệ thống liên tục nhận dữ liệu từ hai nguồn chính:  
Ảnh vệ tinh: Dữ liệu hình ảnh thể hiện độ phủ mây, hoàn lưu khí quyển.  
Trạm khí tượng IoT: Các chỉ số dạng chuỗi thời gian (time-series) như nhiệt độ, độ ẩm, tốc độ gió, lượng mưa, chỉ số AQI.  
Xử lý tại Backend (Java Spring Boot): Dữ liệu thô được gửi về server Spring Boot thông qua các RESTful API hoặc giao thức MQTT (nếu kết nối trực tiếp với trạm IoT). Tại đây, Controller sẽ tiếp nhận, làm sạch dữ liệu (xử lý nhiễu, điền dữ liệu khuyết thiếu) và lưu trữ vào cơ sở dữ liệu.  
2\. Luồng Xử lý AI Đa mô thức (AI Engine & Digital Twin)  
Dữ liệu sau khi làm sạch sẽ được đẩy sang phân hệ AI để tính toán và nội suy.  
Xử lý hình ảnh & Mô phỏng (Vision-Language/Transformer): Mô hình Transformer trích xuất đặc trưng từ ảnh vệ tinh kết hợp với các ma trận dữ liệu số từ trạm khí tượng. Từ đó, AI học được các quy luật vật lý và render ra các bản đồ dự báo nội suy (nhiệt độ, gió, lượng mưa) cho 24h tiếp theo.

Xử lý Ngôn ngữ Tự nhiên (Chatbot): Khối AI Chatbot lắng nghe các lệnh từ nhà nghiên cứu. Khi nhận một câu lệnh (ví dụ: "Nếu áp suất khu vực biển Đông giảm 5% thì lượng mưa thay đổi thế nào?"), LLM sẽ bóc tách các tham số (áp suất, vị trí, tỷ lệ giảm) và truyền vào khối Mô phỏng để tính toán lại kịch bản.

3\. Luồng Tương tác của Người dùng (User Flows)  
Hệ thống phân chia rõ ràng hai luồng hoạt động dựa trên đối tượng sử dụng:

A. Đối với Người dùng phổ thông (Sử dụng Vue 3 Web hoặc Flutter App)  
Bước 1: Người dùng truy cập ứng dụng. Trình duyệt/App gửi HTTP GET Request tới Spring Boot để yêu cầu thông tin thời tiết.

Bước 2: Spring Boot truy xuất dữ liệu dự báo 10 ngày và dữ liệu thời gian thực đã được AI xử lý sẵn (thường được lưu trong bộ nhớ Cache để tăng tốc độ phản hồi).

Bước 3: Giao diện Vue 3/Flutter nhận dữ liệu JSON và render lên màn hình các biểu đồ, widget dự báo, và bản đồ thời tiết cơ bản một cách mượt mà.

B. Đối với Nhà nghiên cứu khí tượng (Sử dụng Web Dashboard chuyên dụng)  
Bước 1: Nhà nghiên cứu đăng nhập vào hệ thống quản trị, mở giao diện Digital Twin.

Bước 2: Họ có thể cấu hình lại các thông số thời tiết trực tiếp trên các form nhập liệu, hoặc chat với AI Chatbot để thiết lập giả thuyết.

Bước 3: Backend Spring Boot nhận thông số điều chỉnh, gửi sang AI Server để kích hoạt quá trình chạy lại mô phỏng (What-if scenario).

Bước 4: AI hoàn tất mô phỏng các trường hợp có thể xảy ra. Kết quả (bản đồ trực quan mới) được đẩy ngược về Web Dashboard theo thời gian thực (thông qua cơ chế WebSocket), cho phép nhà nghiên cứu quan sát ngay lập tức sự thay đổi của các luồng gió, nhiệt độ, và lượng mưa.

4\. Luồng Phản hồi và Tự động tinh chỉnh (Feedback Loop)  
Theo thời gian thực, hệ thống liên tục đối chiếu kết quả dự báo 24h trước đó với dữ liệu thực tế thu thập được từ các trạm khí tượng.

Nếu có sai số do "hiệu ứng cánh bướm", dữ liệu sai số này sẽ được hệ thống ghi nhận, tự động điều chỉnh lại các trọng số (weights) của mô hình dự báo và cảnh báo cho các nhà nghiên cứu thông qua Chatbot.  
