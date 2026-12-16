### 4.7. Ollama và Qwen2.5

#### 4.7.1. Giới thiệu

Ollama là công cụ hỗ trợ chạy và cung cấp mô hình ngôn ngữ thông qua API trên máy chủ [30]. Qwen2.5 là họ mô hình ngôn ngữ lớn có khả năng xử lý và tạo văn bản theo chỉ dẫn [29]. Trong đồ án, Ollama phục vụ mô hình Qwen2.5-3B-Instruct đã tinh chỉnh cho trợ lý thời tiết.

#### 4.7.2. Đặc điểm

- **Triển khai cục bộ:** Ollama nạp mô hình và tiếp nhận yêu cầu từ dịch vụ trợ lý qua API.
- **Lượng tử hóa mô hình:** mô hình được xuất ở định dạng GGUF Q4_K_M để giảm nhu cầu bộ nhớ, phù hợp với GPU 4 GB của máy chủ dự án.
- **Hỗ trợ gọi công cụ:** mô hình giúp xác định công cụ và tham số phù hợp với câu hỏi; số liệu thời tiết được lấy từ các dịch vụ của hệ thống.
