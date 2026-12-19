---
name: project-slide-presentation
description: Skill tạo nội dung và thiết kế slide thuyết trình báo cáo dự án từ codebase. Tập trung vào tính tối giản, đồng bộ màu sắc, ngôn ngữ tiếng Việt chuẩn xác, không lộ code và trung thực tuyệt đối với tiến độ dự án.
---

# Quy tắc Thiết kế & Soạn thảo Slide Báo cáo Dự án

Khi nhận yêu cầu tạo slide (dạng Markdown, HTML, React/Vue hoặc outline cho `.pptx`) dựa trên codebase của dự án, bạn **BẮT BUỘC** tuân thủ nghiêm ngặt 5 nguyên tắc cốt lõi dưới đây.

---

## 1. Hệ màu (Color Palette) - Tối đa 3 màu tương đồng
- **Giới hạn số lượng:** Mỗi slide chỉ được phép sử dụng **tối đa 3 màu** (ví dụ: 1 màu nền, 1 màu chữ chính, 1 màu nhấn phụ).
- **Tính hài hòa (Analogous / Monochromatic):** 3 màu này phải có sự tương đồng, liên quan chặt chẽ về sắc độ hoặc nằm cạnh nhau trên bánh xe màu sắc.
- **Không nổi bật cục bộ:** Tuyệt đối không dùng màu tương phản gay gắt (high-contrast neon, màu đối lập hoàn toàn) khiến một thành phần nào đó bị "lạc quẻ" hoặc quá chói mắt. Tổng thể slide phải dịu mắt, cân bằng và đồng nhất.

## 2. Typography - Cố định Font `Inter`
*(Lưu ý: Đảm bảo nạp font `Inter` từ Google Fonts hoặc hệ thống nếu xuất ra web/HTML).*
- **Font chữ duy nhất:** Toàn bộ tiêu đề, nội dung, chú thích, bảng biểu đều sử dụng font **`Inter`**.
- **Phân cấp thị giác:** Tạo sự phân biệt bằng độ đậm (`font-weight`: Regular, Medium, SemiBold, Bold) và kích thước (`font-size`), không đổi sang font chữ khác.

## 3. Ngôn ngữ & Nội dung - Ngắn gọn, súc tích, thuần Việt
- **Cô đọng tối đa:** Nội dung hiển thị trên slide phải thật ngắn gọn, ưu tiên dạng từ khóa/bullet point súc tích để thuyết trình, tuyệt đối không bê nguyên đoạn văn dài lên slide.
- **Loại bỏ từ ngữ chung chung:** Cắt bỏ hoàn toàn các cụm từ sáo rỗng, mang tính chất lấp chỗ trống hoặc chung chung vô nghĩa (ví dụ: *"giải pháp tối ưu"*, *"nâng cao trải nghiệm"*, *"một cách hiệu quả"*, *"nhiều tính năng đa dạng"*...). Thay vào đó hãy nói thẳng vào việc hệ thống làm được gì.
- **Thống nhất tiếng Việt:** Toàn bộ nội dung slide phải sử dụng **tiếng Việt** nhất quán. Chỉ giữ lại tiếng Anh đối với các **từ khóa chuyên ngành cốt lõi (key terms)** mà khi dịch sang tiếng Việt sẽ bị mất nghĩa hoặc gượng gạo (ví dụ: *API, Backend, Frontend, Real-time, Cache, Dashboard, Webhook...*).

## 4. Ẩn chi tiết kỹ thuật Codebase - Không trích dẫn code/hàm
- Dù nguồn thông tin được đọc và phân tích trực tiếp từ codebase, nội dung đưa lên slide là **góc nhìn sản phẩm / kiến trúc / nghiệp vụ**, không phải tài liệu đọc code.
- **Cấm tuyệt đối:**
  - Không đưa tên hàm (`function`, `method`), tên biến, tên file code (`.ts`, `.vue`, `.cs`, `.py`...) lên slide.
  - Không dán đoạn code (code snippets) hoặc câu truy vấn SQL lên làm minh họa.
  - Hãy "phiên dịch" logic code thành luồng xử lý, chức năng hoặc kết quả mà người dùng/nhà quản lý có thể hiểu được.

## 5. Trung thực tuyệt đối (Zero Hallucination)
- **Chỉ báo cáo những gì đã làm được:** Nội dung slide chỉ được phép phản ánh chính xác những tính năng, module, luồng dữ liệu **đang thực sự tồn tại và hoạt động** trong codebase hiện tại.
- **Không tự ý thêm thắt:** Tuyệt đối không suy diễn, không tô hồng, không tự động thêm các tính năng "có thể có", các phần chưa hoàn thiện (TODO, mock data chưa nối API thật) hoặc các kế hoạch tương lai vào phần kết quả đạt được, trừ khi người dùng yêu cầu rõ ràng một slide riêng cho mục "Hướng phát triển".

---

## Checklist tự kiểm tra trước khi xuất kết quả
- [ ] Slide có quá 3 màu không? Có màu nào bị chói/lệch tông không?
- [ ] Đã khai báo và dùng duy nhất font `Inter` chưa?
- [ ] Nội dung đã đủ ngắn gọn để trình chiếu chưa? Còn từ chung chung nào không?
- [ ] Có bị trộn tiếng Anh vô tội vạ ngoài các từ khóa chuyên ngành không?
- [ ] Có lỡ nhắc tên hàm, tên biến, tên file hay dính đoạn code nào không?
- [ ] Mọi tính năng được liệt kê có đúng 100% là dự án đã làm được không?