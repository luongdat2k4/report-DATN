# Module 1: Trang chủ hệ thống

## 1. Quan sát bản đồ thời tiết thời gian thực

**Tên chức năng:** Quan sát bản đồ thời tiết thời gian thực.

**Chức năng:** Cho phép người dùng xem trạng thái thời tiết hiện tại trên phạm vi toàn lãnh thổ Việt Nam thông qua bản đồ trực quan. Người dùng có thể nắm nhanh khu vực nào đang nóng, có mưa, nhiều mây hoặc có biến động gió đáng chú ý.

**Cơ chế hoạt động:** Hệ thống lấy dữ liệu thời tiết đã được xử lý từ backend, bao gồm dữ liệu trạm khí tượng, dữ liệu vệ tinh và kết quả nội suy của AI. Sau đó giao diện hiển thị dữ liệu lên bản đồ Việt Nam theo các lớp trực quan, có thời điểm cập nhật rõ ràng để người dùng biết dữ liệu đang xem mới đến đâu.

**Vai trò trong module:** Đây là chức năng trung tâm của trang chủ, đóng vai trò cung cấp cái nhìn tổng quan trước khi người dùng đi sâu vào từng địa phương hoặc chuyển sang các module dự báo và mô phỏng.

## 2. Chuyển đổi lớp bản đồ thời tiết

**Tên chức năng:** Chuyển đổi lớp bản đồ thời tiết.

**Chức năng:** Cho phép người dùng lựa chọn loại bản đồ muốn quan sát, gồm bản đồ mây, bản đồ gió, bản đồ nhiệt độ và bản đồ lượng mưa. Mỗi lớp bản đồ thể hiện một nhóm thông tin khí tượng riêng.

**Cơ chế hoạt động:** Khi người dùng chọn một lớp bản đồ, hệ thống giữ nguyên vị trí và mức thu phóng hiện tại, sau đó thay đổi tập dữ liệu đang render trên bản đồ. Mỗi lớp dữ liệu sử dụng quy ước hiển thị riêng, ví dụ nhiệt độ dùng dải màu nóng lạnh, lượng mưa dùng cường độ màu theo mức mưa, gió dùng hướng và tốc độ.

**Vai trò trong module:** Chức năng này giúp trang chủ trở thành công cụ quan sát đa chiều thay vì chỉ hiển thị một loại dữ liệu. Người dùng có thể so sánh nhanh nhiều yếu tố khí tượng trên cùng một khu vực.

## 3. Drill down và roll up theo đơn vị hành chính

**Tên chức năng:** Thu phóng nghiệp vụ theo đơn vị hành chính.

**Chức năng:** Cho phép người dùng đi từ bản đồ toàn quốc xuống tỉnh, xã, phường và quay ngược lại các cấp lớn hơn. Việc xem dữ liệu theo cấp hành chính giúp người dùng kiểm tra thời tiết ở phạm vi phù hợp với nhu cầu.

**Cơ chế hoạt động:** Khi người dùng chọn một đơn vị hành chính hoặc thao tác thu phóng, hệ thống xác định cấp bản đồ hiện tại và tải dữ liệu tương ứng với phạm vi đó. Ở cấp toàn quốc, hệ thống ưu tiên dữ liệu tổng quan; ở cấp tỉnh, xã hoặc phường, hệ thống hiển thị dữ liệu chi tiết hơn theo ranh giới hành chính mới của Việt Nam.

**Vai trò trong module:** Chức năng này tạo cầu nối giữa màn hình tổng quan và nhu cầu tra cứu địa phương. Nó giúp trang chủ phục vụ được cả người dùng muốn xem nhanh cả nước và người dùng cần theo dõi một khu vực cụ thể.

## 4. Xem chỉ số thời tiết tại vùng được chọn

**Tên chức năng:** Hiển thị bộ chỉ số thời tiết theo vùng.

**Chức năng:** Cho phép người dùng chọn một khu vực trên bản đồ để xem các thông số khí tượng hiện tại như nhiệt độ, độ ẩm, ánh sáng, áp suất không khí, tốc độ gió, hướng gió và lượng mưa.

**Cơ chế hoạt động:** Khi người dùng nhấn vào một vùng, hệ thống xác định mã vùng hoặc tọa độ được chọn, sau đó truy xuất bộ chỉ số tương ứng từ backend. Nếu khu vực có nhiều trạm đo, hệ thống có thể dùng giá trị đại diện hoặc giá trị nội suy để phản ánh trạng thái chung của vùng.

**Vai trò trong module:** Chức năng này giúp người dùng hiểu các con số phía sau bản đồ màu. Nó biến bản đồ từ công cụ quan sát trực quan thành công cụ tra cứu dữ liệu thời tiết cụ thể.

## 5. Biểu diễn dữ liệu bằng heatmap

**Tên chức năng:** Biểu diễn heatmap thời tiết.

**Chức năng:** Cho phép hệ thống trình bày các chỉ số có tính phân bố theo không gian như nhiệt độ, lượng mưa, mây hoặc áp suất bằng vùng màu trên bản đồ.

**Cơ chế hoạt động:** Dữ liệu khí tượng được chuyển thành các mức giá trị và ánh xạ sang dải màu tương ứng. Khi người dùng thay đổi lớp bản đồ hoặc mức thu phóng, hệ thống cập nhật lại heatmap theo phạm vi đang hiển thị để giữ tính trực quan và tránh quá tải thông tin.

**Vai trò trong module:** Heatmap giúp người dùng nhận diện nhanh các vùng bất thường như vùng nóng, vùng mưa mạnh hoặc vùng có mật độ mây cao. Đây là cách biểu diễn phù hợp cho bản đồ thời tiết ở quy mô toàn quốc.

## 6. Đồng bộ dữ liệu thời gian thực

**Tên chức năng:** Đồng bộ dữ liệu thời gian thực trên trang chủ.

**Chức năng:** Bảo đảm dữ liệu bản đồ và các chỉ số thời tiết trên trang chủ được cập nhật liên tục theo nguồn dữ liệu mới nhất mà hệ thống nhận được.

**Cơ chế hoạt động:** Hệ thống nhận dữ liệu mới từ backend theo chu kỳ hoặc thông qua cơ chế thời gian thực như WebSocket. Khi có dữ liệu mới, giao diện cập nhật lớp bản đồ và chỉ số đang hiển thị mà không làm mất trạng thái thao tác hiện tại của người dùng.

**Vai trò trong module:** Chức năng này bảo đảm trang chủ phản ánh đúng tính chất thời gian thực của hệ thống. Nó giúp người dùng tin tưởng rằng bản đồ đang xem không phải dữ liệu cũ hoặc dữ liệu tĩnh.
