### 2.5. FastAPI và PyTorch

#### 2.5.1. Giới thiệu

FastAPI là framework Python dùng để xây dựng API, hỗ trợ khai báo kiểu dữ liệu và kiểm tra cấu trúc của yêu cầu gửi đến dịch vụ [11]. PyTorch là thư viện học máy cung cấp các công cụ xử lý tensor, xây dựng, huấn luyện và thực thi mô hình mạng nơ-ron [12]. Hai công nghệ này có thể kết hợp để đưa mô hình trí tuệ nhân tạo vào một dịch vụ có giao diện truy cập rõ ràng.

Trong đồ án, PyTorch được sử dụng cho mô hình xử lý dữ liệu khí tượng và thực hiện suy luận. FastAPI tạo API để dịch vụ mô phỏng gửi tham số đầu vào và nhận kết quả từ máy chủ AI. Cách tổ chức này tách phần tính toán bằng Python khỏi các dịch vụ nghiệp vụ xây dựng bằng Java, đồng thời cho phép các thành phần trao đổi dữ liệu theo cùng một quy trình.

#### 2.5.2. Đặc điểm của FastAPI và PyTorch

FastAPI và PyTorch hỗ trợ những công việc khác nhau trong quá trình triển khai mô hình:

- **Xây dựng API cho mô hình:** FastAPI cho phép định nghĩa điểm truy cập để tiếp nhận yêu cầu mô phỏng và trả về kết quả suy luận.
- **Kiểm tra dữ liệu đầu vào:** kiểu dữ liệu và cấu trúc yêu cầu có thể được khai báo rõ ràng, giúp phát hiện trường bị thiếu hoặc sai định dạng trước khi đưa dữ liệu vào mô hình.
- **Xử lý dữ liệu dạng tensor:** PyTorch hỗ trợ các phép tính trên dữ liệu nhiều chiều, phù hợp với dữ liệu khí tượng gồm nhiều biến, vị trí và mốc thời gian.
- **Hỗ trợ huấn luyện và đánh giá:** PyTorch cung cấp các công cụ để điều chỉnh mô hình, chạy thử và so sánh kết quả giữa các lần thực nghiệm.
- **Tách biệt dịch vụ AI:** phần chạy mô hình có thể được phát triển và triển khai riêng, giúp các dịch vụ web không phải chứa trực tiếp mã xử lý học máy.

#### 2.5.3. Lý do lựa chọn FastAPI và PyTorch

- Chức năng mô phỏng cần tiếp nhận các điều kiện đầu vào và tạo kết quả từ mô hình khí tượng. PyTorch phù hợp với việc xây dựng và thực thi các phép tính học máy trên dữ liệu nhiều chiều của bài toán.
- Quá trình nghiên cứu có thể cần thay đổi cấu trúc mô hình, tham số và cách chuẩn bị dữ liệu. Hệ sinh thái Python cùng PyTorch tạo thuận lợi cho việc thử nghiệm và đánh giá các phương án.
- FastAPI cung cấp giao diện để dịch vụ mô phỏng gọi mô hình theo yêu cầu. Nhờ đó, kết quả suy luận có thể được đưa vào hệ thống mà không cần tích hợp trực tiếp mã Python vào các dịch vụ Java.
- Kiểm tra dữ liệu đầu vào trước khi chạy mô hình giúp hạn chế yêu cầu sai cấu trúc, đặc biệt khi một lần mô phỏng có nhiều tham số về vùng, thời gian và điều kiện xử lý.
- Dữ liệu tái phân tích như ERA5 có thể được sử dụng làm cơ sở chuẩn bị dữ liệu nghiên cứu [3]. Việc dùng PyTorch hỗ trợ huấn luyện và đánh giá mô hình trên dữ liệu phù hợp; kết quả vẫn cần được kiểm tra và trình bày cùng giới hạn của từng lần chạy.
