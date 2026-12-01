### 3.13. Module trao đổi với trợ lý thời tiết

Luồng hội thoại và xác nhận mô phỏng được mô tả tại Hình 19.

```mermaid
flowchart LR
    subgraph U["Người dùng"]
      direction TB
      U0((Bắt đầu))
      U1["Mở hoặc tạo hội thoại"]
      U2["Nhập câu hỏi hoặc bổ sung thông tin"]
      U3{"Xác nhận mô phỏng?"}
      UZ(((Kết thúc)))
    end
    subgraph S["Hệ thống"]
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

**Hình 19: Biểu đồ hoạt động module trao đổi với trợ lý thời tiết**

Người dùng gửi câu hỏi trong hội thoại thuộc tài khoản của mình. Hệ thống kết hợp luật và mô hình ngôn ngữ để hiểu yêu cầu, kế thừa ngữ cảnh khi phù hợp, rồi lấy số liệu từ dịch vụ nghiệp vụ. Nhánh trả lời thông tin bao gồm tra cứu thời tiết, hiện tượng nguy hiểm và giải thích kết quả phiên mô phỏng được phép truy cập. Nếu thiếu dữ liệu, trợ lý thông báo rõ thay vì tự sinh số liệu. Với yêu cầu mô phỏng mới, hệ thống kiểm tra vai trò, địa điểm và giới hạn trước khi hiển thị thẻ đề xuất. Việc tạo kịch bản và chạy chỉ diễn ra sau xác nhận; kết quả có thể là hoàn tất, còn đang chạy hoặc thất bại. Người dùng có thể tiếp tục hội thoại bằng câu hỏi mới sau mỗi lượt xử lý.
