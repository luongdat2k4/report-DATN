### 2.5. FastAPI và PyTorch

#### 2.5.1. Giới thiệu

FastAPI là framework Python dùng để xây dựng API, hỗ trợ khai báo kiểu và kiểm tra cấu trúc dữ liệu đầu vào [11]. PyTorch cung cấp các công cụ xử lý tensor, xây dựng, huấn luyện và thực thi mô hình mạng nơ-ron [12]. Trong đồ án, FastAPI tạo giao diện truy cập máy chủ AI, còn PyTorch thực hiện tính toán và suy luận trên dữ liệu khí tượng.

#### 2.5.2. Đặc điểm của FastAPI và PyTorch

- **Tiếp nhận yêu cầu có cấu trúc:** FastAPI định nghĩa điểm truy cập và kiểm tra các trường đầu vào trước khi chuyển dữ liệu sang bước xử lý mô hình.
- **Tính toán trên tensor:** PyTorch hỗ trợ dữ liệu nhiều chiều, phù hợp với các biến khí tượng được tổ chức theo vị trí và thời gian, đồng thời cung cấp công cụ huấn luyện và đánh giá mô hình.
- **Triển khai AI thành dịch vụ riêng:** mã Python được tách khỏi các dịch vụ Java; yêu cầu và kết quả suy luận được trao đổi qua API.

#### 2.5.3. Lý do lựa chọn FastAPI và PyTorch

Chức năng mô phỏng cần kết nối quá trình nghiên cứu mô hình với hệ thống ứng dụng. PyTorch hỗ trợ thử nghiệm cấu trúc mạng, tham số và cách chuẩn bị dữ liệu; FastAPI giúp đưa mô hình vào quy trình xử lý của dịch vụ mô phỏng. Việc tách dịch vụ cho phép điều chỉnh phần AI mà vẫn duy trì giao diện trao đổi với các thành phần nghiệp vụ. Dữ liệu tái phân tích như ERA5 có thể làm cơ sở cho nghiên cứu [3]; cách sử dụng dữ liệu, huấn luyện và đánh giá được trình bày ở Chương 3.
