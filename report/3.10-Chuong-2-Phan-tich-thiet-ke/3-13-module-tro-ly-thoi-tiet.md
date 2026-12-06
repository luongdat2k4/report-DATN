### 3.13. Module trao đổi với trợ lý thời tiết

Luồng khung chat trên web được mô tả tại Hình 19a; luồng màn hình trợ lý riêng trên app được mô tả tại Hình 19b.

**Luồng trên web**

```mermaid
flowchart LR
    subgraph U["Người dùng trên web"]
      direction TB
      U0((Bắt đầu))
      U1["Mở khung chat web; chọn hoặc tạo hội thoại"]
      U2["Nhập câu hỏi hoặc bổ sung thông tin"]
      U3{"Xác nhận mô phỏng?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Giao diện web và hệ thống"]
      direction TB
      S0{"Phiên đăng nhập và quyền sở hữu hợp lệ?"}
      S1["Thông báo cần đăng nhập hoặc không tìm thấy hội thoại"]
      S2["Nhận diện ý định, địa điểm và thời gian theo ngữ cảnh"]
      S3{"Đủ thông tin cho yêu cầu?"}
      S4["Hỏi lại hoặc hướng dẫn phạm vi hỗ trợ"]
      S5{"Yêu cầu đề xuất mô phỏng?"}
      S6["Lấy dữ liệu nghiệp vụ, trả lời và lưu hội thoại"]
      S7{"Đủ quyền và tham số hợp lệ?"}
      S8["Thông báo thiếu quyền hoặc thông số cần sửa"]
      S9["Lưu đề xuất và hiển thị thẻ thông số"]
      S10["Đánh dấu đã hủy"]
      S11["Kiểm tra lại quyền và trạng thái thẻ; tạo kịch bản và yêu cầu chạy"]
      S12["Cập nhật kết quả, mã phiên đang chạy hoặc lý do lỗi"]
    end
    U0 --> U1 --> S0
    S0 -- Không --> S1 --> UZ
    S0 -- Có --> U2 --> S2 --> S3
    S3 -- Không --> S4 --> U2
    S3 -- Có --> S5
    S5 -- Không --> S6 --> UZ
    S5 -- Có --> S7
    S7 -- Không --> S8 --> U2
    S7 -- Có --> S9 --> U3
    U3 -- Hủy --> S10 --> UZ
    U3 -- Xác nhận --> S11 --> S12 --> UZ
```

**Hình 19a: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết trên web**

Người dùng gửi câu hỏi trong hội thoại thuộc tài khoản của mình. Hệ thống kết hợp luật và mô hình ngôn ngữ để hiểu yêu cầu, kế thừa ngữ cảnh khi phù hợp, rồi lấy số liệu từ dịch vụ nghiệp vụ. Nhánh trả lời thông tin bao gồm tra cứu thời tiết, hiện tượng nguy hiểm và giải thích kết quả phiên mô phỏng được phép truy cập. Nếu thiếu dữ liệu, trợ lý thông báo rõ thay vì tự sinh số liệu. Với yêu cầu mô phỏng mới, hệ thống kiểm tra vai trò, địa điểm và giới hạn trước khi hiển thị thẻ đề xuất. Việc tạo kịch bản và chạy chỉ diễn ra sau xác nhận; kết quả có thể là hoàn tất, còn đang chạy hoặc thất bại. Người dùng có thể tiếp tục hội thoại bằng câu hỏi mới sau mỗi lượt xử lý.

**Luồng trên ứng dụng di động**

```mermaid
flowchart LR
    subgraph U["Người dùng trên app"]
      direction TB
      U0((Bắt đầu))
      U1["Mở Tài khoản → Trợ lý thời tiết"]
      U2["Chọn hội thoại hoặc tạo hội thoại mới trên giao diện"]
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
    end
    U0 --> U1
    U1 --> S1
    S1 --> S2
    S2 -- Không --> S3
    S3 -- Thử lại --> S1
    S2 -- Có --> S4
    S4 --> U2
    U2 --> U3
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

App mở trợ lý từ Tài khoản và tải hội thoại đầu tiên nếu có. Tạo hội thoại mới trên giao diện chỉ bỏ lựa chọn hiện tại; bản ghi mới được tạo khi gửi câu đầu tiên. Khi gửi, app hiển thị tin nhắn tạm và trạng thái chờ, sau đó thay bằng câu hỏi và phản hồi đã lưu. Nếu gửi lỗi, app bỏ tin tạm và phục hồi ô nhập khi chưa có nội dung khác. Thẻ mô phỏng gọi xác nhận hoặc hủy theo lựa chọn người dùng, rồi thay bằng phản hồi cập nhật từ backend; app không tự chạy đề xuất và không tự điều hướng tới danh sách phiên. Lịch sử cho phép chọn hoặc xóa hội thoại của tài khoản.
