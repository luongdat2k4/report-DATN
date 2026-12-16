### 4.2. React và thư viện bản đồ web

#### 4.2.1. Giới thiệu

React là thư viện JavaScript xây dựng giao diện từ các thành phần độc lập, có thể tái sử dụng [8]. Trong đồ án, React được dùng cho ứng dụng web; Vite hỗ trợ phát triển và đóng gói. Leaflet và MapLibre GL [24] phục vụ hiển thị bản đồ nền, ranh giới hành chính và các lớp dữ liệu thời tiết. Leaflet cung cấp các thao tác với điểm, đường và lớp phủ bản đồ [13].

#### 4.2.2. Đặc điểm của React và thư viện bản đồ web

- **Giao diện theo thành phần:** bộ lọc, chú giải, bảng kết quả và biểu đồ có thể được xây dựng riêng, tái sử dụng giữa các màn hình.
- **Cập nhật theo trạng thái:** giao diện phản ánh thay đổi về địa điểm, chỉ số và thời điểm được chọn; dữ liệu được nhận qua API phía máy chủ.
- **Biểu diễn dữ liệu không gian:** các thư viện bản đồ hỗ trợ phóng to, thu nhỏ, di chuyển và hiển thị lớp dữ liệu, kết hợp với bảng, biểu đồ để quan sát theo vị trí và thời gian.
