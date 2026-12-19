# Học lại dự án WeatherTwin AI

Thư mục này gom tài liệu để **tự học và hiểu những gì dự án đã làm**, chia theo ba phần việc:

| # | Phần việc | File |
|---|---|---|
| 1 | Phát triển Frontend, Backend | [01-frontend-backend.md](01-frontend-backend.md) |
| 2 | Phát triển giao diện ứng dụng trên di động | [02-mobile-app.md](02-mobile-app.md) |
| 3 | Xây dựng và huấn luyện mô hình Attention U-Net | [03-attention-unet.md](03-attention-unet.md) |
| 4 | Xây dựng và huấn luyện mô hình ConvLSTM | [04-convlstm.md](04-convlstm.md) |
| 5 | Mô hình U-Net (mô hình thắng, đang chạy thật) | [05-unet.md](05-unet.md) |
| 6 | Mô hình Swin U-Net | [06-swin-unet.md](06-swin-unet.md) |
| 7 | Cách trả lời "4 mô hình này là gì, tại sao dùng" | [07-tra-loi-4-mo-hinh.md](07-tra-loi-4-mo-hinh.md) |
| 8 | Tiền xử lý dữ liệu ERA5 (dùng chung cho 4 mô hình) | [08-tien-xu-ly-era5.md](08-tien-xu-ly-era5.md) |

## Bức tranh chung (đọc trước)

WeatherTwin AI là đồ án *"Digital Twin – Dự báo & mô phỏng thời tiết bằng AI"* cho Việt Nam (34 tỉnh / 3.321 xã sau sáp nhập 2025).

```mermaid
flowchart TB
    user(["Người dùng"])
    web["Web<br/>React + Vite · Front_End/"]
    app["App di động<br/>Flutter · DATN_Mobile/"]
    gw["api-gateway :8080<br/>/api/v1/** · kiểm tra JWT · CORS"]
    reg[("service-registry<br/>Eureka")]
    cfg[("config-service<br/>cấu hình tập trung")]

    subgraph svc["Các service nghiệp vụ"]
        auth["authen-service<br/>đăng nhập"]
        s1["service1<br/>bản đồ, cảnh báo"]
        s2["service2<br/>dự báo theo vị trí"]
        sim["simulation-service<br/>mô phỏng what-if, Dữ liệu & AI"]
        chat["chatbot-service<br/>trợ lý AI"]
    end

    engine["ai-engine :8090<br/>Python FastAPI, chạy model AI"]
    train["ai-training<br/>huấn luyện trên ERA5 · Colab/Kaggle"]
    mongo[("MongoDB")]
    hz[("Hazelcast cache")]
    ext["Nguồn ngoài<br/>Open-Meteo · GDACS · GloFAS"]

    user --> web & app
    web & app -->|"cùng một REST API"| gw
    gw -->|"tìm service qua Eureka"| svc
    svc -.-> reg
    svc -.-> cfg
    sim --> engine
    chat --> sim
    train -->|"artifact model"| engine
    svc --> mongo
    svc --> hz
    s1 & s2 --> ext
```

Hai ý quan trọng nhất của đề tài:

1. **Dự báo** (trang Bản đồ, trang Dự báo) lấy từ Open-Meteo, **không dùng AI**.
2. **AI chỉ dùng cho Mô phỏng what-if** (digital twin): "nếu vùng R nóng hơn / khối không khí lạnh mạnh hơn… thì thời tiết
   các tỉnh thay đổi ra sao?". Model AI là một *emulator* học từ ERA5, cuộn từng bước 6 giờ.

## Cách học gợi ý

1. Đọc file 01 để nắm luồng một request đi từ giao diện → gateway → service → MongoDB.
2. Đọc file 02 để thấy cùng API đó được app di động dùng lại thế nào.
3. Đọc file 08 để biết dữ liệu ERA5 được chuẩn bị thế nào trước khi vào mô hình.
   Sau đó đọc các file mô hình để hiểu phần AI, nên theo thứ tự 05 (U-Net, là nền) → 03 (Attention U-Net) → 06 (Swin U-Net) →
   04 (ConvLSTM). Mỗi file có Phase 1 (giải thích dễ hiểu, không cần nền kỹ thuật) và Phase 2 (kiến
   trúc, code, huấn luyện, đánh giá).
4. Mỗi file có mục **"Tự kiểm tra"** ở cuối: trả lời được hết là đã hiểu phần đó.
5. Đọc file 07 cuối cùng để luyện cách trình bày 4 mô hình khi bị hỏi.

## Tài liệu gốc trong repo (nguồn của các file ở đây)

- Backend: [Back_End/README.md](../../Back_End/README.md), [Back_End/AGENTS.md](../../Back_End/AGENTS.md)
- Frontend: [Front_End/README.md](../../Front_End/README.md)
- AI: [Back_End/ai-training/README.md](../../Back_End/ai-training/README.md), [Back_End/ai-engine/README.md](../../Back_End/ai-engine/README.md)
- Lý thuyết chi tiết từng model (đã có sẵn): [design-note/theory/](../theory/)
