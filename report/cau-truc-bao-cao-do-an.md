# CẤU TRÚC CHUẨN BÁO CÁO ĐỒ ÁN TỐT NGHIỆP

Tài liệu này mô tả đầy đủ thứ tự các phần, yêu cầu nội dung từng mục, quy định đặt tiêu đề hình/bảng/code và các lỗi cần tránh. Dùng làm checklist khi viết và khi duyệt lại báo cáo.

---

## 0. THỨ TỰ TỔNG THỂ CÁC PHẦN

| STT | Phần | Bắt buộc | Đánh số trang |
|---|---|---|---|
| 1 | Trang bìa chính | Bắt buộc | Không đánh |
| 2 | Trang bìa phụ (nếu biểu mẫu yêu cầu) | Tùy biểu mẫu | Không đánh |
| 3 | Nhận xét, đánh giá, cho điểm (Giảng viên phản biện) | Bắt buộc | Không đánh |
| 4 | Nhận xét, đánh giá, cho điểm (Giảng viên hướng dẫn) | Bắt buộc | Không đánh |
| 5 | Lời cam đoan (nếu biểu mẫu yêu cầu) | Tùy biểu mẫu | Không đánh |
| 6 | Lời cảm ơn | Bắt buộc | Không đánh |
| 7 | Mục lục | Bắt buộc | i, ii, iii... |
| 8 | Danh mục bảng | Bắt buộc | i, ii, iii... |
| 9 | Danh mục hình vẽ | Bắt buộc | i, ii, iii... |
| 10 | Danh mục từ viết tắt | Bắt buộc nếu có >= 3 từ viết tắt | i, ii, iii... |
| 11 | PHẦN MỞ ĐẦU | Bắt buộc | 1, 2, 3... |
| 12 | CHƯƠNG 1: CƠ SỞ LÝ THUYẾT | Bắt buộc | 1, 2, 3... |
| 13 | CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG | Bắt buộc | 1, 2, 3... |
| 14 | CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT | Bắt buộc | 1, 2, 3... |
| 15 | CHƯƠNG 4: PHÁT TRIỂN ỨNG DỤNG | Bắt buộc | 1, 2, 3... |
| 16 | KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN | Bắt buộc | 1, 2, 3... |
| 17 | Tài liệu tham khảo | Bắt buộc | 1, 2, 3... |
| 18 | Phụ lục (nếu có) | Tùy chọn | 1, 2, 3... |

Nguyên tắc: toàn bộ phần trước "PHẦN MỞ ĐẦU" đánh số La Mã; từ "PHẦN MỞ ĐẦU" trở đi đánh số Ả Rập, chạy liên tục đến hết báo cáo.

---

## 1. QUY ĐỊNH CHUNG VỀ TRÌNH BÀY

| Hạng mục | Quy định |
|---|---|
| Khổ giấy | A4, in một mặt (hoặc hai mặt nếu được yêu cầu) |
| Font chữ | Times New Roman, bảng mã Unicode, ngôn ngữ Tiếng Việt |
| Cỡ chữ thân bài | 13 pt (một số biểu mẫu dùng 12 pt) |
| Giãn dòng | 1.3 – 1.5 lines |
| Giãn đoạn | 6 pt trước/sau đoạn; không dùng Enter để ngắt trang |
| Lề | Trên 3 cm, dưới 3 cm, trái 3.5 cm, phải 2 cm |
| Căn lề | Hai bên (Justify), thụt đầu dòng 1 cm |
| Đánh số trang | Giữa hoặc góc phải chân trang, bắt đầu từ PHẦN MỞ ĐẦU |
| Header | Tên chương đang đọc (nếu biểu mẫu yêu cầu) |
| Đánh số chương | CHƯƠNG 1, CHƯƠNG 2, CHƯƠNG 3, CHƯƠNG 4 (chữ in hoa, in đậm) |
| Đánh số mục | Cấp 1: `1.`, cấp 2: `1.1.`, cấp 3: `1.1.1.` — thống nhất toàn báo cáo |
| Số hình/bảng | Số Ả Rập, tăng dần, không trùng, không nhảy số |
| Từ viết tắt | Lần xuất hiện đầu tiên ghi đầy đủ kèm ngoặc: "Application Programming Interface (API)" |
| Thuật ngữ tiếng Anh | Giữ nguyên, in nghiêng hoặc để bình thường nhưng phải thống nhất toàn bài |
| Ngôi xưng | Không dùng "tôi", dùng "nhóm thực hiện", "đồ án", "hệ thống", hoặc câu bị động |
| Thì | Hiện tại đơn cho mô tả hệ thống, quá khứ đơn cho phần đã thực hiện |
| Mỗi chương | Phải có 1 đoạn dẫn chương (2–4 câu) ở đầu và 1 đoạn kết chương (2–4 câu) ở cuối |
| Mục lục | Tự động sinh từ Heading 1/2/3, không gõ tay; cập nhật lại số trang lần cuối |

Lưu ý: các thông số font/lề ở trên là mặc định phổ biến, phải đối chiếu lại với biểu mẫu chính thức của Học viện/Khoa trước khi in.

---

## 2. QUY ĐỊNH TIÊU ĐỀ HÌNH, BẢNG, CÔNG THỨC, CODE

### 2.1. Hình vẽ, sơ đồ, ảnh chụp màn hình

**Cú pháp tiêu đề:**

```
Hình <số>: <Mô tả ngắn gọn, viết hoa chữ đầu, không dấu chấm cuối>
```

**Vị trí:** đặt **BÊN DƯỚI** hình, cùng một khối với hình (không bị ngắt trang).

**Định dạng:** căn giữa, in nghiêng (hoặc thường), cỡ 12 pt, cùng font thân bài, cách hình 6 pt.

**Quy tắc nội dung tiêu đề:**

| Quy tắc | Đúng | Sai |
|---|---|---|
| Viết hoa chữ đầu, phần còn lại chữ thường | Hình 3: Biểu đồ hoạt động module đăng ký | Hình 3: BIỂU ĐỒ HOẠT ĐỘNG MODULE ĐĂNG KÝ |
| Không dấu chấm cuối | Hình 8: Giao diện tạo bài đăng | Hình 8: Giao diện tạo bài đăng. |
| Nêu đúng loại đối tượng | Biểu đồ, sơ đồ, giao diện, kiến trúc, mô hình | "Hình ảnh minh họa", "cái này" |
| Thống nhất một từ cho một loại | Dùng "Giao diện ..." cho toàn bộ ảnh chụp app | Lúc "Màn hình ...", lúc "Giao diện ...", lúc "Module ..." |
| Đủ nghĩa khi đứng một mình trong Danh mục hình | Hình 17: Giao diện tạo chuyến đi | Hình 17: Màn hình 1 |
| Không ghi thông tin nội bộ | Hình 13: Cấu hình thư viện phía Android | Hình 13: File build.gradle của Phú |

**Phân loại tiêu đề theo loại hình:**

| Loại | Mẫu tiêu đề | Ví dụ |
|---|---|---|
| Biểu đồ use case | `Hình N: Biểu đồ use case <phạm vi>` | Hình 1: Biểu đồ use case tổng quát của hệ thống |
| Biểu đồ lớp | `Hình N: Biểu đồ lớp <phạm vi>` | Hình 2: Biểu đồ lớp của hệ thống |
| Biểu đồ hoạt động | `Hình N: Biểu đồ hoạt động module <tên>` | Hình 3: Biểu đồ hoạt động module đăng ký |
| Biểu đồ tuần tự | `Hình N: Biểu đồ tuần tự <chức năng>` | Hình 5: Biểu đồ tuần tự chức năng đăng nhập |
| Kiến trúc | `Hình N: Kiến trúc <thành phần> của hệ thống` | Hình 12: Kiến trúc tổng thể của hệ thống |
| Giao diện app | `Hình N: Giao diện <chức năng> (<trạng thái>)` | Hình 18: Giao diện thêm kế hoạch cho chuyến đi |
| Cấu hình | `Hình N: Cấu hình <đối tượng> trên <nền tảng>` | Hình 15: Cấu hình đăng nhập Google trên Firebase Console |
| Mô hình lý thuyết | `Hình N: Mô hình <tên mô hình>` | Hình 4: Mô hình MVVM |

**Yêu cầu kỹ thuật với hình:**

1. Hình phải được **nhắc đến trong văn bản trước khi xuất hiện**, dùng đúng số: "Quy trình được mô tả tại Hình 6".
2. Không dùng "hình dưới đây", "hình sau", "bảng bên trên".
3. Độ phân giải >= 300 dpi; không mờ, không vỡ nét, không nghiêng, không chụp kèm viền cửa sổ IDE/trình duyệt nếu không cần.
4. Kích thước hình không vượt quá vùng lề trái–phải; hình dài phải cắt thành nhiều hình con (a), (b) và ghi chú dưới tiêu đề.
5. Ảnh chụp màn hình phải **che dữ liệu nhạy cảm**: email cá nhân, số điện thoại, API key, token, mật khẩu.
6. Hình lấy từ nguồn ngoài phải ghi nguồn ngay dưới tiêu đề: `Nguồn: [3]`.
7. Không đặt hình ngay sau tiêu đề mục mà không có câu dẫn.
8. Mỗi hình chỉ mô tả một nội dung; không ghép 5–6 màn hình rời rạc vào 1 hình nếu không cùng một luồng.

**Đánh số hình — chọn 1 trong 2 kiểu và dùng thống nhất:**

| Kiểu | Mẫu | Khi nào dùng |
|---|---|---|
| Liên tục toàn báo cáo | Hình 1 → Hình 23 | Báo cáo < 30 hình, đang dùng trong `goc.md` |
| Theo chương | Hình 1.1, Hình 2.4, Hình 3.6 | Báo cáo nhiều hình, dễ chèn thêm mà không đánh lại toàn bộ |

### 2.2. Bảng biểu

**Cú pháp tiêu đề:**

```
Bảng <số>: <Mô tả ngắn gọn, viết hoa chữ đầu, không dấu chấm cuối>
```

**Vị trí:** đặt **BÊN TRÊN** bảng, cùng một khối với bảng.

**Định dạng:** căn giữa hoặc căn trái theo biểu mẫu; nhãn "Bảng N:" in đậm; cỡ 12 pt.

**Yêu cầu nội dung bảng:**

1. Bảng phải có dòng tiêu đề cột, in đậm.
2. Cột STT chỉ dùng khi bảng liệt kê danh sách.
3. Không để ô trống; dùng "Không có" hoặc "–".
4. Bảng dài hơn 1 trang phải lặp lại dòng tiêu đề ở trang sau.
5. Không dùng bảng để trình bày đoạn văn dài; đoạn văn phải viết dưới dạng văn bản.
6. Đơn vị đo phải ghi trong tiêu đề cột: `Thời gian (ms)`, `Chi phí (VND)`.
7. Bảng phải được nhắc đến trong văn bản: "Kịch bản chức năng được trình bày trong Bảng 5".
8. Bảng số liệu lấy từ nguồn ngoài phải ghi nguồn dưới bảng: `Nguồn: ...`.

### 2.3. Công thức

- Căn giữa, đánh số trong ngoặc đơn ở lề phải: `(1)`, `(2)`.
- Ký hiệu phải được giải thích ngay sau công thức: "trong đó *n* là số lượng bản ghi".
- Không chèn công thức dưới dạng ảnh.

### 2.4. Đoạn mã nguồn (code)

**Cú pháp tiêu đề:**

```
Đoạn code <số>: <Mô tả chức năng của đoạn code, không dấu chấm cuối>
```

**Vị trí:** đặt **BÊN TRÊN** khối code.

**Định dạng:** font monospace (Consolas/Courier New), cỡ 10–11 pt, nền xám nhạt hoặc khung viền, không xuống dòng tự động làm vỡ code.

**Yêu cầu:**

1. Mỗi đoạn code <= 40 dòng; đoạn dài phải cắt và chỉ giữ phần cốt lõi.
2. Phải có **ít nhất 1 câu giải thích trước** và **1 câu kết luận sau** mỗi đoạn code.
3. Không dán nguyên file; chỉ dán hàm/phương thức liên quan trực tiếp đến nội dung đang trình bày.
4. Không để lộ `apiKey`, `secret`, mật khẩu, token, URL nội bộ. Thay bằng `***`.
5. Giữ nguyên định dạng, không Việt hóa tên biến/hàm.
6. Nếu code viết tay lại từ IDE, phải giữ đúng thụt lề và dấu ngoặc như bản gốc.
7. Không trộn nhiều ngôn ngữ trong 1 khối code không liên quan.

---

## 3. CHI TIẾT TỪNG PHẦN

### 3.1. Trang bìa chính

**Nội dung bắt buộc, theo thứ tự từ trên xuống:**

1. Tên Học viện (in hoa, đậm) và tên Khoa.
2. Logo Học viện (nếu biểu mẫu có).
3. Dòng "ĐỒ ÁN TỐT NGHIỆP".
4. "ĐỀ TÀI:" + tên đề tài (in hoa, đậm, không viết tắt, không quá 2 dòng).
5. Giảng viên hướng dẫn: học hàm/học vị + họ tên.
6. Danh sách sinh viên: họ tên đầy đủ + mã sinh viên.
7. Khóa học, hệ đào tạo.
8. Địa điểm và thời gian: "Hà Nội, tháng .../20...".

**Yêu cầu:**

- Không đánh số trang.
- Không có header/footer.
- Tên đề tài trên bìa phải **trùng tuyệt đối** với tên đề tài trong quyết định giao đề tài, trong Mục lục và trong phần mở đầu.
- Không dùng viết tắt trong tên đề tài.
- Căn giữa toàn trang, khoảng cách dòng hợp lý, không để tràn trang.

### 3.2. Nhận xét, đánh giá, cho điểm

**Nội dung:** giữ nguyên biểu mẫu của Học viện, gồm 2 trang riêng:

1. Nhận xét của Giảng viên phản biện: ô nhận xét, ô điểm (số và bằng chữ), ô đồng ý/không đồng ý cho bảo vệ, ngày tháng, chữ ký.
2. Nhận xét của Giảng viên hướng dẫn: cấu trúc tương tự.

**Yêu cầu:** không tự viết nội dung nhận xét; không đánh số trang; không thay đổi bố cục biểu mẫu.

### 3.3. Lời cảm ơn

**Nội dung bắt buộc:**

1. Cảm ơn Học viện/Khoa và tập thể giảng viên.
2. Cảm ơn giảng viên hướng dẫn, nêu rõ đóng góp (định hướng, góp ý, hỗ trợ chuyên môn).
3. Cảm ơn gia đình, bạn bè, tập thể lớp.
4. Câu kết và lời chúc.

**Yêu cầu:**

- Độ dài 1/2 – 1 trang, không quá 3 đoạn lớn.
- Không dùng ngôi "tôi" nếu nhóm thực hiện; dùng "chúng em".
- Ghi địa điểm, thời gian và chữ ký nhóm ở cuối (nếu biểu mẫu yêu cầu).
- Không đưa nội dung chuyên môn, số liệu, kết quả vào phần này.

### 3.4. Mục lục

**Yêu cầu:**

- Sinh tự động từ Heading của Word/Google Docs, không gõ tay.
- Hiển thị tối thiểu 3 cấp: Chương → mục → tiểu mục.
- Bao gồm: PHẦN MỞ ĐẦU, các chương, KẾT LUẬN, Tài liệu tham khảo, Phụ lục.
- Tên mục trong Mục lục phải **trùng từng chữ** với tiêu đề trong thân bài.
- Số trang phải cập nhật lại ở bước cuối cùng (F9 / Refresh).
- Không đưa các mục quá nhỏ (cấp 4) vào Mục lục.

### 3.5. Danh mục bảng

**Yêu cầu:**

- Liệt kê **toàn bộ** bảng trong báo cáo, đúng thứ tự số.
- Mỗi dòng: `Bảng <số>: <tên bảng>` + số trang.
- Tên bảng ghi giống 100% tiêu đề bảng trong thân bài.
- Không trùng số, không thiếu bảng nào.

### 3.6. Danh mục hình vẽ

**Yêu cầu:**

- Tiêu đề mục dùng thống nhất "DANH MỤC HÌNH VẼ" (không dùng "Danh mục ảnh").
- Liệt kê toàn bộ hình/biểu đồ/sơ đồ/ảnh giao diện, đúng thứ tự số.
- Mỗi dòng: `Hình <số>: <tên hình>` + số trang.
- Không đưa bảng vào danh mục hình và ngược lại.

### 3.7. Danh mục từ viết tắt

**Yêu cầu:** bảng 3 cột `STT | Từ viết tắt | Giải thích`. Chỉ liệt kê từ viết tắt thực sự dùng trong báo cáo, sắp xếp theo bảng chữ cái.

### 3.8. PHẦN MỞ ĐẦU

Bắt buộc gồm 6 mục, đánh số 1 → 6:

#### 1. Phát biểu bài toán

- Nêu bối cảnh thực tế và vấn đề cần giải quyết.
- Chỉ ra các hạn chế của giải pháp hiện có (3–5 ý, mỗi ý 2–4 câu).
- Kết đoạn: khẳng định sự cần thiết của hệ thống.
- **Độ dài:** 1–1.5 trang. **Không** đưa giải pháp chi tiết ở mục này.

#### 2. Lý do chọn đề tài

- Chia thành các tiểu mục theo khía cạnh (quản lý/lập lịch, cộng đồng/chia sẻ, ...).
- Mỗi tiểu mục phải có đủ 3 phần: **Ý nghĩa – Mục tiêu – Tác động**.
- Không lặp lại nguyên văn phần "Phát biểu bài toán".

#### 3. Mục tiêu đề tài

- Trình bày dạng gạch đầu dòng theo nhóm mục tiêu.
- Mỗi mục tiêu phải **kiểm chứng được** bằng kết quả mô hình ở Chương 3 hoặc chức năng, kết quả ứng dụng ở Chương 4.
- Không dùng mục tiêu chung chung ("nâng cao trải nghiệm") mà không có chức năng tương ứng.

#### 4. Phạm vi đồ án

- Tách 2 phần: **phạm vi lý thuyết** và **phạm vi ứng dụng thực tế**.
- Nêu rõ: nền tảng (Android), công nghệ, nhóm chức năng làm được, nhóm chức năng **không** làm.
- Nêu giới hạn dữ liệu/người dùng/thiết bị nếu có.

#### 5. Cấu trúc đồ án

- Liệt kê 4 chương, mỗi chương 1–2 câu tóm tắt nội dung.
- Đánh số chương phải khớp với thân bài.

#### 6. Phân công công việc

- Dạng bảng: mỗi cột 1 thành viên, mỗi ô liệt kê đầu việc cụ thể.
- Đầu việc phải tương ứng với công việc xây dựng, huấn luyện và đánh giá mô hình ở Chương 3 hoặc phát triển ứng dụng ở Chương 4.
- Không ghi "làm tất cả", "hỗ trợ chung".

**Độ dài gợi ý toàn phần:** 5–7 trang.

### 3.9. CHƯƠNG 1: CƠ SỞ LÝ THUYẾT

**Cấu trúc:**

```
CHƯƠNG 1: CƠ SỞ LÝ THUYẾT
  1. Giới thiệu
    1.1. Định nghĩa và tính chất cơ bản
    1.2. Ứng dụng và phát triển
  2. Các công nghệ và công cụ sử dụng
    2.1. <Công nghệ 1>
      2.1.1. Giới thiệu
      2.1.2. Đặc điểm
      2.1.3. Lý do lựa chọn
    2.2. <Công nghệ 2>  (cùng cấu trúc 3 mục con)
    2.3. <Công nghệ 3>  (cùng cấu trúc 3 mục con)
  3. Kiến trúc ứng dụng
    3.1. Frontend
    3.2. Backend
```

**Yêu cầu từng mục:**

| Mục | Nội dung bắt buộc | Lỗi thường gặp |
|---|---|---|
| 1. Giới thiệu | Định nghĩa khái niệm trung tâm, tính chất, phân loại, giá trị thực tiễn | Viết lan man, không có định nghĩa rõ |
| 1.1 | Phải có 1 định nghĩa được trích dẫn nguồn + các tính chất dạng gạch đầu dòng | Chỉ mô tả cảm tính, không có nguồn |
| 1.2 | Xu hướng phát triển, ứng dụng thực tế, lợi ích | Trùng lặp với phần Lý do chọn đề tài |
| 2.x.1 Giới thiệu | Nguồn gốc, nhà phát triển, mục đích, phiên bản đang dùng | Không nêu phiên bản |
| 2.x.2 Đặc điểm | 4–6 đặc điểm kỹ thuật, mỗi ý 1–2 câu | Liệt kê marketing, không có ý kỹ thuật |
| 2.x.3 Lý do lựa chọn | Gắn đặc điểm kỹ thuật với yêu cầu cụ thể của đồ án | Lý do chung chung ("phổ biến", "dễ dùng") |
| 3. Kiến trúc | Sơ đồ kiến trúc tổng thể (Hình) + phân tách Frontend/Backend + luồng dữ liệu | Không có hình, chỉ mô tả chữ |

**Yêu cầu chung Chương 1:**

- Mọi công nghệ nêu ở đây **phải được dùng thật** ở Chương 3 hoặc Chương 4; không đưa công nghệ "cho đẹp".
- Mọi khẳng định lý thuyết phải có trích dẫn `[n]` trỏ đến Tài liệu tham khảo.
- Không chép nguyên văn tài liệu; phải diễn giải và có câu dẫn.
- Độ dài gợi ý: 10–14 trang.

### 3.10. CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG

**Cấu trúc:**

```
CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG
  1. Sơ đồ tổng quan use case của hệ thống
    1.1. Tác nhân của hệ thống      (bảng mô tả tác nhân)
    1.2. Biểu đồ use case tổng quát (hình)
    1.3. Biểu đồ lớp                (hình)
  2. Một số chức năng chính của hệ thống
    2.1. <Chức năng 1>
    2.2. <Chức năng 2>
    ...
  3. Biểu đồ hoạt động
    3.1. Module <chức năng 1>
    3.2. Module <chức năng 2>
    ...
```

**Yêu cầu mục 1:**

- Bảng mô tả tác nhân: cột `STT | Tác nhân | Mô tả` (mô tả 1–2 câu, nêu quyền hạn chính).
- Biểu đồ use case tổng quát: có đủ tác nhân, use case, quan hệ `include`/`extend` nếu dùng.
- Biểu đồ lớp: đủ lớp, thuộc tính, phương thức, quan hệ bội số; phải khớp với cấu trúc dữ liệu thực tế ở Chương 4.
- Mỗi hình phải có 1 đoạn văn giải thích ngay dưới hình (3–6 câu).

**Yêu cầu mục 2 — mỗi chức năng gồm 2 phần:**

**(a) Đoạn mô tả chức năng** (1 đoạn 3–5 câu): chức năng cho phép ai làm gì, dữ liệu vào/ra, điều kiện áp dụng.

**(b) Bảng kịch bản use case** với đúng 5 trường:

| Trường | Nội dung yêu cầu |
|---|---|
| Tên use case | Động từ + đối tượng, viết hoa chữ đầu |
| Tác nhân chính | Tên tác nhân, khớp với mục 1.1 |
| Điều kiện | Trạng thái hệ thống/người dùng trước khi bắt đầu |
| Đảm bảo tối thiểu | Hệ thống luôn đạt được kể cả khi thất bại |
| Đảm bảo thành công | Kết quả khi luồng chính hoàn tất |

Sau bảng là 3 mục bắt buộc:

1. **Chuỗi sự kiện chính:** đánh số 1, 2, 3...; mỗi bước bắt đầu bằng chủ thể (Người dùng / Hệ thống), mô tả 1 hành động.
2. **Ngoại lệ:** đánh số theo bước gây lỗi `4.1`, `4.1.1`; mỗi ngoại lệ phải có cách hệ thống xử lý.
3. **Luồng thay thế** (nếu có): kịch bản khác vẫn dẫn đến thành công.

**Yêu cầu mục 3 — mỗi module:**

- 1 biểu đồ hoạt động (Hình) + 1 đoạn mô tả 4–8 câu đi theo đúng luồng: bắt đầu → hành động → kiểm tra điều kiện → nhánh thành công/thất bại → kết thúc.
- Tên module trong tiêu đề mục, tiêu đề hình và đoạn mô tả phải giống nhau.
- Số module phải tương ứng 1–1 với số chức năng ở mục 2.

**Yêu cầu chung Chương 2:**

- Không mô tả code, không dán code ở chương này.
- Mọi chức năng ở Chương 2 phải được phát triển ở Chương 4 (hoặc ghi rõ "không triển khai").
- Độ dài gợi ý: 20–25 trang.

### 3.11. CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT

**Định hướng trình bày:** trình bày quá trình xây dựng các mô hình từ dữ liệu ERA5 đến kết quả thực nghiệm và lựa chọn phiên bản phục vụ mô phỏng. Phạm vi gồm bốn mô hình: U-Net, Attention U-Net, Swin U-Net và ConvLSTM. Phân biệt rõ mô hình đã cài đặt, đã huấn luyện và đã có kết quả đánh giá; không mặc định cả bốn mô hình đều đã hoàn thành thực nghiệm.

**Cấu trúc:**

```
CHƯƠNG 3: XÂY DỰNG, HUẤN LUYỆN VÀ ĐÁNH GIÁ CÁC MÔ HÌNH MÔ PHỎNG THỜI TIẾT
  3.1. Phát biểu bài toán và mục tiêu mô hình hóa
  3.2. Nguồn dữ liệu và đặc điểm dữ liệu
  3.3. Tiền xử lý và xây dựng tập dữ liệu
  3.4. Thiết kế các mô hình
    3.4.1. Mô hình U-Net
    3.4.2. Mô hình Attention U-Net
    3.4.3. Mô hình Swin U-Net
    3.4.4. Mô hình ConvLSTM
  3.5. Thiết lập và quá trình huấn luyện
  3.6. Phương pháp đánh giá
  3.7. Kết quả thực nghiệm và thảo luận
  3.8. Đóng gói mô hình phục vụ tích hợp
  3.9. Kết chương
```

**Yêu cầu mục 3.1 — Phát biểu bài toán và mục tiêu mô hình hóa:**

- Nêu vai trò của mô hình trong chức năng mô phỏng kịch bản what-if; phân biệt với dự báo thông thường lấy từ Open-Meteo.
- Xác định đầu vào, đầu ra, các biến khí tượng, miền không gian, bước thời gian và hạn mô phỏng theo cấu hình thực tế.
- Giải thích cách học chuyển trạng thái, học phần dư và chạy cuộn nhiều bước nếu được sử dụng; nêu giả định và phạm vi áp dụng.
- Có sơ đồ tổng quan: dữ liệu → tiền xử lý → huấn luyện → đánh giá → lựa chọn và đóng gói mô hình.

**Yêu cầu mục 3.2 — Nguồn dữ liệu và đặc điểm dữ liệu:**

- Giới thiệu nguồn ERA5, trích dẫn tài liệu nguồn và giải thích lý do lựa chọn.
- Nêu khoảng thời gian, miền địa lý, độ phân giải không gian và thời gian, định dạng lưu trữ và quy mô dữ liệu thực tế đã sử dụng.
- Lập bảng: `Biến | Ý nghĩa | Đơn vị | Vai trò đầu vào/đầu ra | Phép biến đổi (nếu có)`; phân biệt biến khí tượng, dữ liệu tĩnh và đặc trưng thời gian.
- Phân biệt miền tính toán với vùng đánh giá; không đồng nhất dữ liệu tái phân tích với số đo trực tiếp tại trạm.

**Yêu cầu mục 3.3 — Tiền xử lý và xây dựng tập dữ liệu:**

- Mô tả kiểm tra dữ liệu, xử lý thiếu hoặc trùng mốc, đồng bộ lưới và thời gian, chuyển đổi đơn vị, biến đổi và chuẩn hóa theo quy trình thực tế.
- Nêu cách tạo mẫu đầu vào–đầu ra, số mốc lịch sử, khoảng dự đoán và kích thước tensor; chỉ rõ khác biệt giữa các mô hình nếu có.
- Lập bảng chia train/validation/test theo thời gian, gồm khoảng thời gian và số mẫu hợp lệ. Tránh chồng lấn cửa sổ dữ liệu giữa các tập gây rò rỉ thông tin tương lai.
- Các thống kê chuẩn hóa và thống kê phục vụ học phần dư phải tính từ tập train; lưu lại để dùng nhất quán khi đánh giá và suy luận.
- Trình bày dữ liệu và quy trình dùng chung một lần; tổng hợp khác biệt theo mô hình bằng bảng khi cần.

**Yêu cầu mục 3.4 — Thiết kế các mô hình:**

- Trình bày đủ bốn kiến trúc: U-Net, Attention U-Net, Swin U-Net và ConvLSTM. Mỗi mô hình cần có mục tiêu lựa chọn, sơ đồ kiến trúc được hiện thực, kích thước đầu vào–đầu ra và các khối xử lý chính.
- Nêu những điều chỉnh so với kiến trúc tham khảo, lý do điều chỉnh và nguồn trích dẫn; phân biệt kiến trúc kế thừa với phần nhóm thực hiện bổ sung.
- Làm rõ cách xử lý thông tin không gian và thời gian, đường truyền đặc trưng, đầu ra dự đoán và xử lý kích thước lưới theo từng mô hình.
- Có bảng so sánh kiến trúc, số mốc đầu vào và số tham số khi đã thống kê thực tế. Không suy ra mô hình tốt nhất chỉ từ độ phức tạp kiến trúc.
- Chương 1 trình bày nguyên lý nền tảng; mục này tập trung vào thiết kế cụ thể áp dụng trong đồ án.

**Yêu cầu mục 3.5 — Thiết lập và quá trình huấn luyện:**

- Nêu môi trường thực nghiệm: phần cứng, GPU, bộ nhớ, phần mềm và phiên bản chính; mô tả điều kiện chạy khi báo cáo thời gian huấn luyện.
- Lập bảng cấu hình theo từng mô hình: số epoch, batch size, learning rate, optimizer, scheduler, hàm mất mát, số bước rollout và seed khi áp dụng.
- Giải thích hàm mất mát, trọng số theo biến hoặc không gian nếu có; nêu cách chọn checkpoint dựa trên tập validation và điều kiện dừng.
- Mô tả các giai đoạn huấn luyện thực tế, cách khôi phục lần chạy và điều chỉnh cấu hình có ảnh hưởng đến kết quả. Phân biệt cấu hình dự kiến với cấu hình đã chạy.
- Đồ thị loss train/validation phải lấy từ log thực nghiệm; ghi rõ mô hình, lần chạy và ý nghĩa đại lượng trên các trục.

**Yêu cầu mục 3.6 — Phương pháp đánh giá:**

- Xác định tập test độc lập, vùng đánh giá, các biến và hạn dự báo được chấm; giải thích cách ghép mẫu, xử lý thiếu và tổng hợp sai số.
- Định nghĩa chỉ số thực sự sử dụng như MAE, RMSE; nêu công thức, đơn vị, trọng số và cách hoàn nguyên về đơn vị vật lý khi đánh giá.
- Có phương pháp đối chứng duy trì trạng thái (persistence). Nêu điều kiện so sánh chung về dữ liệu, vùng và hạn dự báo giữa bốn mô hình, đồng thời chỉ rõ khác biệt về đầu vào hoặc tài nguyên.
- Tập validation dùng để chọn mô hình và cấu hình; tập test dùng để báo cáo kết quả cuối cùng. Không sử dụng kết quả test để liên tục điều chỉnh mô hình.
- Phân biệt đánh giá dự đoán trên dữ liệu lịch sử với kiểm tra hành vi what-if. Với what-if, kiểm tra trường hợp không điều chỉnh, phản ứng với thay đổi tham số, tính ổn định nhiều bước và giới hạn vật lý; nêu phạm vi kết luận khi thiếu dữ liệu đối chứng cho kịch bản giả định.

**Yêu cầu mục 3.7 — Kết quả thực nghiệm và thảo luận:**

- Tổng hợp mức hoàn thành thực nghiệm của cả bốn mô hình. Chỉ đưa số liệu có log hoặc tệp kết quả kiểm chứng; ghi rõ chưa có kết quả đối với mô hình chưa chạy xong.
- So sánh sai số theo biến và hạn dự báo với persistence; bổ sung đồ thị sai số theo thời gian và bản đồ trường dự đoán, trường tham chiếu, sai số cho các trường hợp tiêu biểu.
- Đơn vị, miền đánh giá và điều kiện thực nghiệm phải đi kèm bảng, hình. Không cộng trực tiếp sai số của các biến khác đơn vị thành một chỉ số chung khi chưa định nghĩa phép chuẩn hóa và trọng số.
- Phân tích nguyên nhân khác biệt, sai số tích lũy khi rollout, ưu điểm, hạn chế và trường hợp hoạt động chưa tốt. Nếu báo cáo nhiều seed, nêu kết quả tổng hợp và độ biến động.
- Nêu căn cứ lựa chọn phiên bản đưa vào ứng dụng, xét chất lượng, tính ổn định và tài nguyên hoặc thời gian suy luận đã đo. Nếu bằng chứng chưa đủ, ghi rõ chưa thể kết luận mô hình tốt nhất.
- Diễn giải kết quả đúng phạm vi; kiểm tra tính hợp lý của what-if chưa tự xác nhận tác động nhân quả của kịch bản ngoài thực tế.

**Yêu cầu mục 3.8 — Đóng gói mô hình phục vụ tích hợp:**

- Mô tả thành phần gói triển khai thực tế: trọng số, cấu hình kiến trúc, danh sách và thứ tự biến, thống kê chuẩn hóa, bước thời gian, phiên bản và thông tin đánh giá liên quan.
- Nêu yêu cầu đầu vào–đầu ra và cách bảo đảm tiền xử lý khi suy luận thống nhất với huấn luyện.
- Kết thúc ở gói mô hình sẵn sàng tích hợp. Việc đăng ký phiên bản, nạp vào FastAPI, gọi suy luận và xử lý phiên mô phỏng được trình bày ở Chương 4.

**Yêu cầu chung Chương 3:**

- Có đoạn dẫn chương và kết chương; nối kết mục tiêu mô hình hóa với kết quả thực nghiệm và giới hạn đạt được.
- Phần dữ liệu, quy trình và phương pháp đánh giá dùng chung được trình bày một lần; khác biệt giữa bốn mô hình phải được chỉ rõ.
- Tập trung vào quyết định thiết kế, cách thực hiện và bằng chứng kết quả. Chỉ trích mã nguồn cốt lõi khi cần; cấu hình đầy đủ, lệnh chạy và bảng kết quả dài có thể đưa vào phụ lục.
- Không thay thế kết quả thực nghiệm bằng mô tả mã nguồn hoặc ảnh giao diện quản lý mô hình. Không tự điền số liệu huấn luyện, độ chính xác hoặc thời gian chạy.
- Độ dài gợi ý: 15–25 trang, điều chỉnh theo khối lượng thực nghiệm thực tế.

### 3.12. CHƯƠNG 4: PHÁT TRIỂN ỨNG DỤNG

**Định hướng trình bày:** trình bày gọn kết quả phát triển WeatherTwin AI trên web và app theo nhóm chức năng. Ảnh giao diện minh chứng cho sản phẩm, phần giải thích tập trung vào cách hiện thực và những xử lý kỹ thuật quan trọng. Ưu tiên dung lượng cho bản đồ, dự báo và tích hợp mô hình mô phỏng.

**Cấu trúc:**

```
CHƯƠNG 4: PHÁT TRIỂN ỨNG DỤNG
  4.1. Môi trường và tổ chức triển khai
  4.2. Kết quả phát triển các nhóm chức năng
    4.2.1. Tài khoản và cá nhân hóa
    4.2.2. Bản đồ, dự báo và cảnh báo thời tiết
    4.2.3. Thiết lập mô phỏng và khai thác kết quả
    4.2.4. Tra cứu dữ liệu và quản trị
    4.2.5. Trợ lý thời tiết và thông báo
  4.3. Tích hợp mô hình vào ứng dụng
  4.4. Kiểm thử và đánh giá
  Kết chương
```

**Phân bổ dung lượng gợi ý (bao gồm hình và bảng):**

| Phần | Dung lượng dự kiến |
|---|---|
| Dẫn chương và 4.1 | 2–3 trang |
| 4.2. Kết quả phát triển các nhóm chức năng | 9–12 trang |
| 4.3. Tích hợp mô hình vào ứng dụng | 3–4 trang |
| 4.4. Kiểm thử và đánh giá | 3–4 trang |
| Kết chương | Khoảng 1/2 trang |

Mục tiêu khoảng **20–22 trang**, có thể điều chỉnh trong khoảng **18–24 trang** sau khi dàn trang, tùy lượng ảnh cần thiết và yêu cầu chính thức của Khoa. Các khoảng phân bổ là định hướng, không phải số trang tối thiểu cho từng mục.

**Yêu cầu mục 4.1 — Môi trường và tổ chức triển khai:**

- Dùng một bảng công nghệ thực tế: `Thành phần | Công nghệ/công cụ | Phiên bản | Vai trò`. Ghi ngắn môi trường chạy web, app và backend; không giới thiệu lại lý thuyết công nghệ ở Chương 1.
- Dùng một sơ đồ thành phần hoặc triển khai để thể hiện web, app, gateway, các dịch vụ backend, AI engine và nơi lưu dữ liệu. Giải thích ngắn thành phần dùng chung, thành phần riêng và cách kết nối.
- Nêu cấu hình, trình tự khởi động hoặc điều kiện chạy quan trọng; chi tiết cổng dịch vụ, câu lệnh và cấu hình dài đưa vào phụ lục nếu cần.
- Tóm tắt các cơ chế dùng chung như xác thực, phân quyền, kết nối API và xử lý lỗi tại đây; các mục sau chỉ bổ sung xử lý riêng.
- Không bắt buộc ảnh IDE, danh sách thư viện hoặc ảnh cấu hình. Không liệt kê công cụ chưa sử dụng.

**Yêu cầu mục 4.2 — Kết quả phát triển các nhóm chức năng:**

Gom các chức năng liên quan của Chương 2 vào năm nhóm dưới đây, trình bày web và app cùng nhau. Không tách mỗi chức năng nhỏ thành một mục lớn và không bắt buộc lặp lại năm phần trình bày cho từng chức năng như cách tổ chức theo module riêng lẻ.

| Nhóm | Phạm vi nội dung |
|---|---|
| 4.2.1. Tài khoản và cá nhân hóa | Đăng ký, đăng nhập, hồ sơ, mật khẩu và tùy chọn; mô tả gọn luồng sử dụng, chỉ giải thích thêm cơ chế tài khoản đáng chú ý |
| 4.2.2. Bản đồ, dự báo và cảnh báo thời tiết | Các lớp bản đồ, thời gian, dự báo theo vị trí, cảnh báo, địa điểm yêu thích và cấu hình đi lại; ưu tiên luồng khai thác thông tin chính |
| 4.2.3. Thiết lập mô phỏng và khai thác kết quả | Giao diện tạo kịch bản, theo dõi phiên, xem bản đồ/biểu đồ kết quả, đánh giá và xuất kết quả; cơ chế tích hợp mô hình trình bày tại 4.3 |
| 4.2.4. Tra cứu dữ liệu và quản trị | Tra cứu và xuất dữ liệu, quản lý nguồn, phiên bản mô hình, người dùng, vai trò và nhật ký; làm rõ phạm vi theo quyền |
| 4.2.5. Trợ lý thời tiết và thông báo | Hội thoại, truy vấn thông tin, xác nhận hành động, lịch sử chat, hộp thông báo và cài đặt thông báo |

- Mỗi nhóm thường gồm: **một đoạn giới thiệu phạm vi → ảnh giao diện tiêu biểu → một hoặc hai đoạn giải thích luồng hoạt động và xử lý chính**. Có thể viết dài hơn cho nhóm bản đồ, dự báo và mô phỏng khi cần.
- Nêu rõ chức năng trên web/app và khác biệt có ý nghĩa; nghiệp vụ hoặc backend dùng chung chỉ giải thích một lần. Không yêu cầu hai nền tảng có đầy đủ chức năng giống nhau.
- Chọn xử lý kỹ thuật có giá trị giải thích; thao tác nhập biểu mẫu, CRUD và gọi API thông thường mô tả ngắn bằng lời. Không kể lại đặc tả use case hoặc liệt kê toàn bộ endpoint.
- Không tách mục kết quả, kiểm thử và hạn chế cho từng chức năng. Các giới hạn, phần chưa hoàn thành và kết quả kiểm thử được tổng hợp tại 4.4; chỉ nhắc tại đây nếu cần để hiểu đúng giao diện hoặc phạm vi sử dụng.
- Lập một bảng đối chiếu ngắn với Chương 2: `Chức năng/nhóm chức năng | Mục trình bày | Phạm vi trên web | Phạm vi trên app`. Bảng này thể hiện mức hiện thực, không thay cho bằng chứng kiểm thử tại 4.4.

**Yêu cầu mục 4.3 — Tích hợp mô hình vào ứng dụng:**

- Dẫn chiếu mô hình và gói mô hình đã trình bày ở Chương 3; mô tả cách lựa chọn phiên bản, nạp mô hình và kết nối dịch vụ suy luận với backend.
- Giải thích luồng xuyên suốt: **tiếp nhận kịch bản → kiểm tra và chuẩn bị đầu vào → gọi suy luận → quản lý trạng thái phiên → lưu và trả kết quả cho giao diện**. Có thể dùng một sơ đồ luồng để giảm diễn giải dài.
- Làm rõ cách giữ thống nhất đặc trưng, đơn vị và định dạng dữ liệu giữa huấn luyện với suy luận; dẫn chiếu quy trình tiền xử lý ở Chương 3 thay vì trình bày lại.
- Chọn một vài xử lý cốt lõi để phân tích, chẳng hạn quản lý phiên, xử lý khi mô hình chưa sẵn sàng hoặc suy luận thất bại. Chỉ mô tả chạy bất đồng bộ, thử lại hay khôi phục nếu thực tế có triển khai.
- Không lặp lại ảnh thao tác ở 4.2.3, thuật toán huấn luyện hoặc bảng kết quả thực nghiệm của Chương 3.

**Yêu cầu về ảnh giao diện và mã nguồn chọn lọc:**

- Dùng **ảnh chụp thật từ ứng dụng đang chạy**. Ưu tiên ảnh bản đồ, dự báo, mô phỏng và kết quả; các màn hình tài khoản hoặc quản trị tương tự nhau chỉ cần ảnh đại diện.
- Không bắt buộc mỗi chức năng có ảnh riêng hoặc một cặp ảnh web/app. Toàn chương cần thể hiện cả hai nền tảng; chọn ảnh bổ sung của nền tảng còn lại khi có khác biệt đáng giải thích.
- Trong Chương 4, mỗi ảnh giao diện trình bày thành một hình riêng, có số, câu dẫn và chú thích riêng; không ghép web/app hoặc nhiều màn hình thành hình con. Chọn ảnh đại diện để kiểm soát dung lượng, giữ chữ đủ rõ và không chụp lại cùng một màn hình ở nhiều mục.
- Chọn một vài trạng thái lỗi tiêu biểu khi cần; các trường hợp còn lại tổng hợp trong bảng kiểm thử. Mỗi hình có câu dẫn, chú thích rõ nền tảng và phần giải thích ngắn theo quy định tại mục 2.1.
- Chỉ giữ một vài đoạn code làm rõ xử lý cốt lõi của toàn chương; không quy định số đoạn tối thiểu cho mỗi nhóm. Ưu tiên khoảng 10–25 dòng/đoạn, tuân thủ mục 2.4.
- Khi phân tích code, nêu hàm/thành phần chứa xử lý, vấn đề cần giải quyết và cách hoạt động; không diễn giải từng dòng. Mã nguồn dài, danh sách API và cấu hình chi tiết đưa vào phụ lục hoặc dẫn đến kho mã nguồn.

**Yêu cầu mục 4.4 — Kiểm thử và đánh giá:**

- Nêu ngắn môi trường, phạm vi và cách kiểm thử trên web, app cùng các luồng tích hợp qua backend và AI engine.
- Tổng hợp các kịch bản tiêu biểu bằng bảng: `Nhóm chức năng | Nền tảng | Kịch bản | Kết quả mong đợi | Kết quả thực tế | Đánh giá`. Kịch bản chi tiết đưa vào phụ lục khi cần.
- Bao gồm luồng thành công, dữ liệu không hợp lệ và lỗi quan trọng; ưu tiên kiểm chứng luồng từ tạo kịch bản đến nhận kết quả mô phỏng và tính nhất quán của dữ liệu dùng chung trên web/app.
- Chỉ ghi đã kiểm thử hoặc đạt yêu cầu khi có bằng chứng thực tế; không suy ra kết quả chạy từ việc đọc code. Phép đo hiệu năng, nếu có, phải nêu điều kiện đo.
- Đối chiếu với mục tiêu và chức năng ở Chương 2, tổng hợp phần đã hoàn thành, phần chưa triển khai, khác biệt giữa hai nền tảng và hạn chế còn lại. Không lặp lại toàn bộ bảng phạm vi ở 4.2.

**Yêu cầu chung Chương 4:**

- Có đoạn dẫn chương và đoạn kết chương ngắn, mỗi đoạn 2–4 câu; kết chương không cần tách thành mục đánh số riêng.
- Mọi chức năng ở Chương 2 phải đối chiếu được với một nhóm chức năng ở Chương 4 hoặc được ghi rõ chưa triển khai; không bắt buộc có mục riêng cho từng chức năng.
- Không lặp lý thuyết ở Chương 1, đặc tả ở Chương 2 hoặc quy trình huấn luyện và kết quả thực nghiệm ở Chương 3.
- Khi vượt dung lượng dự kiến, ưu tiên bỏ diễn giải lặp, ảnh tương tự và chi tiết cấu hình; giữ phần giải thích tích hợp mô hình, xử lý chính và bằng chứng kiểm thử.


### 3.13. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

**Tên chương/mục:** dùng thống nhất "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN" (không để "Tổng kết" không số chương).

**Cấu trúc bắt buộc 2 mục:**

#### 1. Kết luận

- **Kết quả đạt được:** gạch đầu dòng, mỗi ý gắn với kết quả mô hình ở Chương 3 hoặc chức năng ứng dụng đã trình bày ở Chương 4.
- **Những điểm hạn chế:** gạch đầu dòng, mỗi hạn chế phải trung thực và có lý do kỹ thuật (phụ thuộc dịch vụ ngoài, cần Internet, giới hạn ngôn ngữ...).
- Không đưa số liệu mới chưa xuất hiện trong thân bài.
- Không mở rộng sang nội dung chưa làm.

#### 2. Hướng phát triển trong tương lai

- 4–6 nhóm định hướng, mỗi nhóm 2–3 ý.
- Mỗi định hướng phải **xuất phát từ một hạn chế đã nêu** ở mục Kết luận.
- Không nêu định hướng mơ hồ ("phát triển thêm nhiều tính năng").

**Độ dài gợi ý:** 2–3 trang.

### 3.14. Tài liệu tham khảo

**Yêu cầu:**

- Đánh số `[1]`, `[2]`... theo **thứ tự xuất hiện** trong bài hoặc theo bảng chữ cái (chọn 1 và thống nhất).
- Mọi tài liệu trong danh mục **phải được trích dẫn** ít nhất 1 lần trong thân bài; ngược lại, mọi trích dẫn `[n]` phải có trong danh mục.
- Tối thiểu 8–12 tài liệu; nên có cả sách/giáo trình, tài liệu chính thức và bài viết chuyên ngành.

**Mẫu trình bày (IEEE):**

| Loại | Mẫu |
|---|---|
| Sách | `[1] T. D. Que, *Phân tích và thiết kế hệ thống thông tin*. Hà Nội: Học viện Công nghệ Bưu chính Viễn thông, 2018.` |
| Tài liệu online | `[2] "Firebase Documentation," Google. [Online]. Available: https://firebase.google.com/docs. [Accessed: Nov. 3, 2026].` |
| Bài báo | `[3] A. B. Author, "Title of paper," *Journal Name*, vol. 1, no. 2, pp. 10–20, 2024.` |

**Lỗi cần tránh:** trộn nhiều kiểu trích dẫn; thiếu ngày truy cập với nguồn online; để link trần không có tên tài liệu; tài liệu không được trích dẫn trong bài.

### 3.15. Phụ lục (nếu có)

- Đặt sau Tài liệu tham khảo, đánh nhãn `PHỤ LỤC A`, `PHỤ LỤC B`.
- Dùng cho: bảng dữ liệu dài, cấu trúc CSDL đầy đủ, kịch bản kiểm thử, mã nguồn dài, biểu mẫu khảo sát.
- Mỗi phụ lục phải được nhắc đến trong thân bài ("xem Phụ lục A").
- Không đặt nội dung quyết định tính đúng đắn của kết quả vào phụ lục.

---

## 4. MẪU TIÊU ĐỀ CHUẨN HÓA (ĐỐI CHIẾU `goc.md`)

| Hiện tại trong `goc.md` | Chuẩn hóa |
|---|---|
| Hình 3: Module đăng ký | Hình 3: Biểu đồ hoạt động module đăng ký |
| Hình 11: Module quản lý thông tin cá nhân | Hình 11: Biểu đồ hoạt động module quản lý thông tin cá nhân |
| Hình 16: Màn hình đăng nhập bằng google | Hình 16: Giao diện đăng nhập bằng Google |
| Hình 17: Màn hình tạo chuyến đi | Hình 17: Giao diện tạo chuyến đi |
| Hình 17: Màn hình xem hồ sơ cá nhân và chỉnh sửa hồ sơ cá nhân | Hình 19: Giao diện xem và chỉnh sửa hồ sơ cá nhân (đang trùng số 17) |
| Hình 20: Màn hình đăng bài | Hình 20: Giao diện tạo bài đăng |
| Hình 21: Màn hình theo dõi người dùng | Hình 21: Giao diện theo dõi người dùng |
| Hình 22: Màn hình tương tác với người dùng khác | Hình 22: Giao diện tương tác với người dùng khác |
| Hình 23: Màn hình tìm kiếm | Hình 23: Giao diện tìm kiếm bài viết và người dùng |
| Bảng 7: Kịch bản cho chức năng Tạo kế bài đăng mới | Bảng 7: Kịch bản chức năng tạo bài đăng mới |
| Hình 13: Cấu hình thư viện được sử dụng phía ứng dụng android | Hình 13: Cấu hình thư viện phía ứng dụng Android |
| "Biều đồ hoạt động" | "Biểu đồ hoạt động" |
| "Danh mục ảnh" | "Danh mục hình vẽ" |

---

## 5. CHECKLIST TRƯỚC KHI NỘP

**Cấu trúc**

- [ ] Đủ 18 phần theo bảng ở mục 0, đúng thứ tự và theo điều kiện áp dụng của từng phần.
- [ ] Có đủ 4 chương + Kết luận + Tài liệu tham khảo.
- [ ] Mỗi chương có đoạn dẫn chương và đoạn kết chương.

**Đánh số và tham chiếu**

- [ ] Số chương/mục nhất quán (không có chỗ dùng `3.1` cho cấp 1, chỗ khác dùng `1.`).
- [ ] Không trùng số hình, trùng số bảng.
- [ ] Mọi hình/bảng đều được nhắc đến trong văn bản bằng số.
- [ ] Số trang trong Mục lục và 2 danh mục đã cập nhật lần cuối.

**Hình và bảng**

- [ ] Tiêu đề hình nằm dưới hình, tiêu đề bảng nằm trên bảng.
- [ ] Không có dấu chấm cuối tiêu đề hình/bảng.
- [ ] Tên hình/bảng trong danh mục giống 100% trong thân bài.
- [ ] Hình đủ nét, không chứa email/token/API key.
- [ ] Ảnh giao diện là ảnh chụp thật, không phải mockup.

**Nội dung**

- [ ] Mỗi chức năng ở Chương 2 đều đối chiếu được với nhóm chức năng ở Chương 4 hoặc được ghi rõ chưa triển khai; không bắt buộc có mục riêng.
- [ ] Chương 3 trình bày đủ bốn mô hình, phân biệt mức hoàn thành và có bằng chứng cho số liệu thực nghiệm.
- [ ] Chất lượng mô hình ở Chương 3 và kết quả kiểm thử ứng dụng ở Chương 4 được đánh giá đúng phạm vi.
- [ ] Mỗi hạn chế ở Kết luận đều có hướng phát triển tương ứng.
- [ ] Mọi `[n]` trong bài đều có trong Tài liệu tham khảo và ngược lại.
- [ ] Không còn văn bản mẫu, chỗ trống `.......`, ghi chú nội bộ, comment code sót lại.
- [ ] Không còn lỗi chính tả lặp từ ("đẩy đủ" → "đầy đủ", "nằng" → "năng", "gữa" → "giữa").

**Trình bày**

- [ ] Font, cỡ chữ, giãn dòng, lề đúng biểu mẫu.
- [ ] Bảng không tràn lề, code không bị xuống dòng vỡ.
- [ ] Đánh số trang đúng quy ước (La Mã/Ả Rập).
- [ ] Xuất PDF và kiểm tra lại toàn bộ trang bị lệch bố cục.
