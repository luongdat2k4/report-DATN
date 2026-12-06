### 3.13. Module trao đổi với trợ lý thời tiết

Luồng khung chat trên web được mô tả tại Hình 19a; luồng màn hình trợ lý riêng trên app được mô tả tại Hình 19b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở khung trợ lý trên website"]
      U2{"Chọn thao tác hội thoại?"}
      U3["Chọn hoặc tạo hội thoại"]
      U4["Nhập câu hỏi hoặc bổ sung thông tin"]
      U5{"Xử lý đề xuất mô phỏng?"}
      U6["Xác nhận xóa hội thoại"]
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S0{"Phiên đăng nhập hợp lệ?"}
      S1["Yêu cầu đăng nhập lại"]
      S2["Tải danh sách hội thoại của tài khoản"]
      S3{"Hội thoại thuộc tài khoản và còn hiệu lực?"}
      S4["Thông báo không tìm thấy hội thoại"]
      S5{"Nội dung hợp lệ và đủ thông tin?"}
      S6["Báo lỗi nội dung hoặc hỏi bổ sung"]
      S7{"Yêu cầu đề xuất mô phỏng?"}
      S8["Lấy dữ liệu, trả lời và lưu hội thoại; báo nếu thiếu số liệu"]
      S9{"Đủ quyền và tham số hợp lệ?"}
      S10["Thông báo thiếu quyền hoặc tham số cần sửa"]
      S11["Lưu đề xuất; hiển thị thẻ thông số"]
      S12["Đánh dấu đề xuất đã hủy"]
      S13["Kiểm tra lại quyền, trạng thái thẻ và mô hình; yêu cầu chạy"]
      S14["Hiển thị kết quả, mã phiên đang chạy hoặc lý do lỗi"]
      S15["Xóa hội thoại được phép; cập nhật danh sách"]
    end
    U0 --> U1 --> S0
    S0 -- Không --> S1 --> UZ
    S0 -- Có --> S2 --> U2
    U2 -- Chọn / tạo hội thoại --> U3 --> S3
    S3 -- Không --> S4 --> U2
    S3 -- Có --> U4 --> S5
    S5 -- Không --> S6 --> U4
    S5 -- Có --> S7
    S7 -- Không --> S8 --> U2
    S7 -- Có --> S9
    S9 -- Không --> S10 --> U4
    S9 -- Có --> S11 --> U5
    U5 -- Hủy --> S12 --> U2
    U5 -- Xác nhận --> S13 --> S14 --> U2
    U5 -- Chưa xử lý --> U2
    U2 -- Hỏi tiếp trong hội thoại hiện tại --> U4
    U2 -- Xóa hội thoại --> U6 --> S15 --> U2
    U2 -- Kết thúc --> UZ
```

**Hình 19a: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết trên web**

Người dùng có thể chọn, tạo, xóa hội thoại hoặc hỏi tiếp sau mỗi phản hồi. Trợ lý trả lời từ dữ liệu nghiệp vụ và yêu cầu bổ sung khi thiếu thông tin. Đề xuất mô phỏng chỉ được thực thi sau xác nhận và kiểm tra lại quyền, trạng thái thẻ cùng khả năng phục vụ của mô hình.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản → Trợ lý thời tiết"]
      U2{"Chọn thao tác hội thoại?"}
      U7["Chọn hội thoại hoặc tạo hội thoại mới"]
      U8["Xác nhận xóa hội thoại"]
      U3["Nhập câu hỏi / chọn gợi ý và gửi"]
      U4{"Chọn xử lý đề xuất mô phỏng?"}
      U5{"Tiếp tục hội thoại?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Ứng dụng di động và hệ thống"]
      direction TB
      S1["Tải danh sách; mở hội thoại đầu nếu có"]
      S2{"Tải hội thoại thành công?"}
      S3["Hiển thị lỗi và cho tải lại"]
      S4["Hiển thị tin nhắn hoặc lời chào"]
      S5["Hiển thị tin tạm; tạo hội thoại nếu chưa có; gửi câu hỏi"]
      S6{"Gửi thành công?"}
      S7["Bỏ tin tạm; báo lỗi và khôi phục ô nhập khi phù hợp"]
      S8["Hiển thị câu hỏi / phản hồi đã lưu; cập nhật lịch sử"]
      S9{"Có thẻ đề xuất đang chờ?"}
      S10["Gửi xác nhận; backend kiểm tra quyền, tạo và chạy mô phỏng"]
      S11["Gửi hủy đề xuất; không chạy mô phỏng"]
      S12{"Thao tác thành công?"}
      S13["Thay thẻ bằng phản hồi cập nhật từ backend"]
      S14["Hiển thị lỗi thao tác"]
      S15["Gửi yêu cầu xóa hội thoại"]
      S16{"Xóa thành công?"}
      S17["Cập nhật lịch sử; mở hội thoại còn lại hoặc trạng thái mới"]
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 -- Thử lại --> S1
    S2 -- Có --> S4
    S4 --> U2
    U2 -- Chọn / tạo --> U7
    U7 --> U3
    U2 -- Hỏi tiếp --> U3
    U2 -- Xóa --> U8
    U8 --> S15 --> S16
    S16 -- Có --> S17 --> U2
    S16 -- Không --> S14
    U2 -- Đóng trợ lý --> UZ
    U3 --> S5
    S5 --> S6
    S6 -- Không --> S7
    S7 --> U3
    S6 -- Có --> S8
    S8 --> S9
    S9 -- Không --> U5
    S9 -- Có --> U4
    U4 -- Xác nhận --> S10
    U4 -- Hủy --> S11
    U4 -- Chưa xử lý thẻ --> U5
    S10 --> S12
    S11 --> S12
    S12 -- Có --> S13
    S12 -- Không --> S14
    S14 --> U5
    S13 --> U5
    U5 -- Có --> U2
    U5 -- Không --> UZ
```

**Hình 19b: Biểu đồ hoạt động trao đổi với trợ lý thời tiết trên ứng dụng di động**

Người dùng chọn, tạo, xóa hội thoại hoặc gửi câu hỏi trên màn hình trợ lý. App hiển thị tin tạm trong khi gửi và khôi phục nội dung khi gửi lỗi; thẻ mô phỏng chỉ được xử lý sau xác nhận hoặc hủy.
