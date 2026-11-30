# **ĐẶC TẢ CHỨC NĂNG CHI TIẾT**

## **Dự án: Ứng dụng Web Digital Twin – Dự báo & Mô phỏng thời tiết theo thời gian thực bằng AI đa mô thức**

---

## **MỤC LỤC**

1. Module 1 – Trang chủ hệ thống (Bản đồ thời tiết thời gian thực)  
2. Module 2 – Dự báo thời tiết theo vị trí cụ thể  
3. Module 3 – Dự báo thời tiết theo thiết lập cá nhân (Mô phỏng "what-if")  
4. Module 4 – Chatbot (tạm hoãn)  
5. Module 5 – Quản lý dữ liệu và AI  
6. Module 6 – Quản lý người dùng và cài đặt  
7. Danh sách thực thể dữ liệu (Data Entities) tổng hợp  
8. Vai trò người dùng (Roles) tổng hợp  
9. Các vấn đề cần chốt thêm với sản phẩm/nghiệp vụ

---

## **MODULE 1: TRANG CHỦ HỆ THỐNG (BẢN ĐỒ THỜI TIẾT THỜI GIAN THỰC)**

### **M1.1 – Quan sát bản đồ thời tiết thời gian thực**

**Mục đích:** Cung cấp cho người dùng cái nhìn tổng quan, trực quan về tình trạng thời tiết trên toàn lãnh thổ Việt Nam.

**Actor:** Tất cả người dùng (kể cả khách chưa đăng nhập).

**Input:**

* Lấy tạm nguồn dữ liệu từ API openweather về thông tin thời tiết

**Luồng xử lý chính:**

1. Khi người dùng truy cập trang chủ, hệ thống gọi API lấy dữ liệu thời tiết hiện tại (mới nhất) theo phạm vi toàn quốc.  
2. Hệ thống render bản đồ nền (map tiles) và phủ lớp dữ liệu thời tiết (overlay) tương ứng lớp mặc định (ví dụ: mây).  
3. Hệ thống thiết lập cơ chế cập nhật dữ liệu định kỳ (polling theo interval, hoặc kênh realtime như WebSocket/SSE) để làm mới dữ liệu trên bản đồ mà không cần người dùng reload trang.  
4. Mỗi lần có dữ liệu mới, hệ thống cập nhật lại lớp overlay tương ứng, giữ nguyên vị trí/zoom hiện tại của người dùng.

**Quy tắc nghiệp vụ:**

* "Thời gian thực" cần được định nghĩa cụ thể: tần suất cập nhật dữ liệu nguồn (ví dụ mỗi 10–15 phút theo chu kỳ vệ tinh/radar) và tần suất đồng bộ tới client (ví dụ mỗi 1–5 phút hoặc theo sự kiện đẩy).  
* Nếu dữ liệu nguồn bị trễ/không có dữ liệu mới, hệ thống cần hiển thị mốc thời gian "cập nhật lần cuối" (timestamp) để người dùng biết độ mới của dữ liệu, tránh gây hiểu nhầm là dữ liệu tức thời.  
* Cần xử lý trường hợp mất kết nối realtime: tự động thử kết nối lại (retry/backoff) và hiển thị trạng thái "mất kết nối dữ liệu" cho người dùng biết.

**Luồng ngoại lệ:**

* Không lấy được dữ liệu (API lỗi/timeout): hiển thị bản đồ nền bình thường, thông báo lỗi nhẹ (toast/banner), cho phép người dùng thử tải lại.  
* Dữ liệu nguồn cho một số khu vực bị thiếu (gap): khu vực đó hiển thị ở trạng thái "không có dữ liệu" thay vì hiển thị sai lệch.

**Output:** Bản đồ Việt Nam hiển thị lớp dữ liệu thời tiết mặc định, có mốc thời gian cập nhật.

**Dữ liệu liên quan:** WeatherSnapshot (khu vực, loại chỉ số, giá trị, thời điểm đo/dự báo, nguồn dữ liệu).

---

### **M1.2 – Chuyển đổi lớp bản đồ thời tiết**

**Mục đích:** Cho phép người dùng chuyển qua lại giữa các lớp dữ liệu khí tượng khác nhau trên cùng một bản đồ.

**Actor:** Tất cả người dùng.

**Input:** Lựa chọn lớp bản đồ từ danh sách: Mây (cloud), Gió (wind), Nhiệt độ (temperature), Lượng mưa (precipitation). *(Cần xác nhận thêm nếu có lớp khác như độ ẩm, áp suất, UV ở màn hình tổng quan hay chỉ có 4 lớp nêu trên).*

**Luồng xử lý chính:**

1. Người dùng chọn 1 lớp từ bộ điều khiển (layer switcher) trên giao diện bản đồ.  
2. Hệ thống kiểm tra dữ liệu của lớp đó đã có trong bộ nhớ đệm (cache) hiện tại của phạm vi/khu vực đang xem hay chưa.  
3. Nếu chưa có: gọi API lấy dữ liệu theo loại lớp \+ phạm vi bản đồ hiện tại \+ thời điểm hiện tại.  
4. Hệ thống thay thế overlay hiện tại bằng overlay của lớp mới (kèm bảng chú giải – legend – tương ứng loại chỉ số và thang giá trị/màu).  
5. Trạng thái lớp đang chọn được lưu lại (session/local state) để không bị mất khi người dùng thao tác zoom/pan tiếp theo.

**Quy tắc nghiệp vụ:**

* Mỗi lớp có một thang màu (color scale) và ngưỡng giá trị riêng — cần chuẩn hóa quy tắc gán màu theo giá trị cho từng loại chỉ số (bảng cấu hình threshold), không hardcode.  
* Chỉ được chọn 1 lớp tại một thời điểm trên bản đồ (không chồng nhiều lớp cùng lúc) — *cần xác nhận với sản phẩm nếu có yêu cầu cho phép xem chồng nhiều lớp trong tương lai*.  
* Việc chuyển lớp không được làm mất vị trí/khu vực đang xem của người dùng.

**Luồng ngoại lệ:**

* Lớp được chọn không có dữ liệu ở khu vực/thời điểm hiện tại → hiển thị thông báo "Không có dữ liệu cho lớp này tại khu vực hiện tại".

**Output:** Bản đồ hiển thị overlay theo lớp mới, kèm chú giải thang màu.

**Dữ liệu liên quan:** `WeatherLayerConfig` (loại lớp, đơn vị đo, thang màu, ngưỡng giá trị).

---

### **M1.3 – Thu phóng bản đồ theo đơn vị hành chính**

**Mục đích:** Cho phép người dùng xem thời tiết từ cấp toàn quốc xuống cấp tỉnh/thành và ngược lại.

**Actor:** Tất cả người dùng.

**Input:** Thao tác zoom (scroll/pinch/nút \+-) hoặc chọn trực tiếp 1 tỉnh/thành trên bản đồ hoặc từ danh sách/tìm kiếm.

**Luồng xử lý chính:**

1. Người dùng zoom vào bản đồ hoặc click chọn một tỉnh/thành.  
2. Hệ thống xác định cấp hành chính tương ứng với mức zoom hiện tại (ví dụ: zoom thấp → cấp quốc gia/vùng; zoom trung → cấp tỉnh; zoom cao → cấp phường).  
3. Hệ thống load lại ranh giới hành chính (boundary polygon) và dữ liệu thời tiết tương ứng cấp đó.  
4. Nếu người dùng click chọn 1 tỉnh cụ thể, bản đồ tự động pan \+ zoom tới ranh giới tỉnh đó (fit bounds).  
5. Khi zoom ra lại (zoom out), hệ thống trả về hiển thị cấp cao hơn tương ứng.

**Quy tắc nghiệp vụ:**

* Cần định nghĩa rõ các ngưỡng mức zoom tương ứng với từng cấp hành chính (quốc gia / tỉnh / huyện...) để đảm bảo trải nghiệm nhất quán.  
* Ranh giới hành chính cần dùng bộ dữ liệu chuẩn (GeoJSON/Shapefile) được xác nhận và cập nhật khi có thay đổi địa giới hành chính.  
* *Lưu ý cập nhật theo địa giới hành chính mới nếu Việt Nam có sáp nhập tỉnh/thành — cần làm rõ nguồn dữ liệu ranh giới sẽ dùng phiên bản nào.*

**Luồng ngoại lệ:**

* Tỉnh/thành không có đủ dữ liệu chi tiết ở mức zoom sâu → hệ thống hiển thị dữ liệu ở mức khái quát gần nhất kèm cảnh báo "dữ liệu chi tiết chưa khả dụng cho khu vực này".

**Output:** Bản đồ zoom tới đúng cấp hành chính mong muốn, dữ liệu thời tiết cập nhật theo phạm vi mới.

**Dữ liệu liên quan:** `AdministrativeBoundary` (cấp, mã vùng, tên, hình học địa lý, cấp cha).

---

### **M1.4 – Hiển thị bộ chỉ số thời tiết theo vùng được chọn**

**Mục đích:** Khi người dùng chọn một khu vực trên bản đồ, hiển thị chi tiết các thông số khí tượng cụ thể của vùng đó (khác với M1.3 – vốn chỉ điều hướng phạm vi bản đồ).

**Actor:** Tất cả người dùng.

**Input:** Vùng/điểm được người dùng click chọn trên bản đồ (tỉnh, khu vực khoanh sẵn, hoặc điểm tọa độ).

**Luồng xử lý chính:**

1. Người dùng click vào một khu vực trên bản đồ.  
2. Hệ thống xác định vùng/điểm đại diện được chọn (mã khu vực hoặc tọa độ trung tâm).  
3. Hệ thống gọi API lấy bộ chỉ số khí tượng hiện tại của khu vực: nhiệt độ, độ ẩm, ánh sáng (bức xạ/UV), áp suất không khí, tốc độ gió, hướng gió, lượng mưa.  
4. Hệ thống hiển thị bộ chỉ số này dưới dạng panel/popup gắn với khu vực được chọn.  
5. Panel đóng khi người dùng click ra ngoài hoặc chọn khu vực khác (thay thế nội dung panel).

**Quy tắc nghiệp vụ:**

* Bộ chỉ số hiển thị phải kèm đơn vị đo rõ ràng (°C/°F, %, hPa, km/h, mm, độ hướng gió...) và tuân theo tùy chọn đơn vị đo cá nhân của người dùng (liên quan M6.4).  
* Nếu 1 hoặc nhiều chỉ số không có dữ liệu tại thời điểm hiện tại, panel vẫn hiển thị các chỉ số có sẵn và đánh dấu chỉ số thiếu là "--" hoặc "chưa có dữ liệu", không được để trống gây hiểu lầm.  
* Panel cần hiển thị thời điểm dữ liệu (timestamp) để người dùng biết độ mới.

**Output:** Panel/popup hiển thị đầy đủ 7 chỉ số khí tượng của khu vực được chọn.

**Dữ liệu liên quan:** `RegionWeatherMetrics` (mã vùng, thời điểm, nhiệt độ, độ ẩm, ánh sáng, áp suất, tốc độ gió, hướng gió, lượng mưa).

---

### **M1.5 – Biểu diễn Heatmap thời tiết**

**Mục đích:** Trực quan hóa các chỉ số thời tiết có tính phân bố không gian bằng vùng màu (heatmap) để người dùng nhanh chóng nhận diện khu vực bất thường.

**Actor:** Hệ thống tự xử lý hiển thị; người dùng quan sát (không thao tác chủ động ngoài việc chọn lớp ở M1.2).

**Input:** Dữ liệu thô của lớp đang chọn (nhiệt độ, lượng mưa, mật độ mây, áp suất) trên phạm vi bản đồ hiện tại.

**Luồng xử lý chính:**

1. Hệ thống lấy tập dữ liệu điểm/lưới (grid) của chỉ số đang hiển thị trong phạm vi bản đồ.  
2. Hệ thống áp dụng thuật toán nội suy không gian (interpolation, ví dụ IDW/Kriging) hoặc dùng dữ liệu lưới có sẵn từ mô hình khí tượng để tạo bề mặt liên tục.  
3. Hệ thống ánh xạ giá trị sang thang màu theo ngưỡng cấu hình cho từng loại chỉ số (tái sử dụng cấu hình ở `WeatherLayerConfig`).  
4. Hệ thống render heatmap dưới dạng lớp phủ (canvas/raster overlay) chồng lên bản đồ nền.  
5. Heatmap tự cập nhật khi: (a) người dùng đổi lớp bản đồ, (b) có dữ liệu mới theo chu kỳ realtime, (c) người dùng pan/zoom sang phạm vi khác.

**Quy tắc nghiệp vụ:**

* Ngưỡng màu cần được xác định theo từng chỉ số một cách khoa học (ví dụ theo thang cảnh báo khí tượng chuẩn của Việt Nam/quốc tế nếu có), không tự đặt tùy tiện.  
* Cần tối ưu hiệu năng khi render heatmap ở phạm vi rộng (toàn quốc) — cân nhắc độ phân giải lưới theo mức zoom để tránh chậm.  
* Khi vùng không có đủ điểm dữ liệu quan trắc để nội suy tin cậy, cần có cơ chế đánh dấu vùng "độ tin cậy thấp" (tùy theo yêu cầu, có thể làm mờ hoặc để trắng).

**Output:** Lớp heatmap phủ trên bản đồ, thể hiện phân bố không gian của chỉ số đang chọn.

**Dữ liệu liên quan:** `WeatherGridData` (lưới tọa độ, giá trị, thời điểm, chỉ số), `WeatherLayerConfig`.

---

## **MODULE 2: DỰ BÁO THỜI TIẾT THEO VỊ TRÍ CỤ THỂ**

### **M2.1 – Xác định vị trí dự báo**

**Mục đích:** Xác định và chuẩn hóa vị trí địa lý làm cơ sở cho toàn bộ dữ liệu dự báo hiển thị sau đó.

**Actor:** Tất cả người dùng.

**Input:** Quyền định vị (Geolocation) của thiết bị, HOẶC lựa chọn thủ công 1 địa điểm (nhập địa chỉ/chọn trên bản đồ).

**Luồng xử lý chính:**

1. Khi vào màn hình dự báo, hệ thống kiểm tra: người dùng đã có vị trí mặc định đã lưu (theo M6.4) chưa.  
2. Nếu chưa có, hệ thống yêu cầu quyền định vị trình duyệt/thiết bị.  
   * Nếu người dùng đồng ý: lấy tọa độ (lat/long) → gọi API reverse-geocoding để xác định tên địa điểm/đơn vị hành chính tương ứng.  
   * Nếu người dùng từ chối hoặc thiết bị không hỗ trợ: yêu cầu người dùng chọn địa điểm thủ công (ô tìm kiếm hoặc chọn trên bản đồ).  
3. Hệ thống chuẩn hóa vị trí thành một mã định danh vùng/địa điểm thống nhất trong hệ thống (không chỉ lưu tọa độ thô) để dùng chung cho toàn bộ các chức năng dự báo tiếp theo (M2.2 → M2.5).  
4. Vị trí được xác định sẽ được set làm "vị trí đang xem hiện tại" trong phiên làm việc (session).

**Quy tắc nghiệp vụ:**

* Vị trí xác định qua GPS cần được ánh xạ (map) về đơn vị hành chính gần nhất (xã/phường) để đồng bộ với dữ liệu dự báo vốn thường theo đơn vị hành chính, tránh lệch tọa độ dẫn đến sai vùng dự báo.  
* Nếu người dùng có "vị trí mặc định" đã cấu hình sẵn (M6.4), ưu tiên dùng vị trí mặc định trừ khi người dùng chủ động đổi.

**Luồng ngoại lệ:**

* Không lấy được vị trí (từ chối quyền, lỗi định vị, không có định vị mặc định): hệ thống hiển thị màn hình yêu cầu chọn địa điểm thủ công, không được to trắng/lỗi.  
* Vị trí nằm ngoài phạm vi dữ liệu hệ thống hỗ trợ (ngoài lãnh thổ VN): thông báo rõ ràng "Hệ thống hiện chỉ hỗ trợ dự báo trong phạm vi Việt Nam".

**Output:** Một vị trí/đơn vị hành chính được xác định và set làm ngữ cảnh (context) cho các chức năng dự báo tiếp theo.

**Dữ liệu liên quan:** `UserLocationContext` (userId/sessionId, mã vùng, tên hiển thị, tọa độ, nguồn xác định: GPS/thủ công).

---

### **M2.2 – Tra cứu dự báo theo địa điểm**

**Mục đích:** Cho phép người dùng chủ động tìm kiếm và xem dự báo tại địa điểm khác với vị trí hiện tại của họ.

**Actor:** Tất cả người dùng.

**Input:** Từ khóa tìm kiếm (tên tỉnh/xã/phường/địa danh).

**Luồng xử lý chính:**

1. Người dùng nhập từ khóa vào ô tìm kiếm.  
2. Hệ thống gợi ý (autocomplete/suggestion) danh sách địa điểm khớp từ khóa, dựa trên danh mục đơn vị hành chính và/hoặc địa danh phổ biến.  
3. Người dùng chọn 1 kết quả.  
4. Hệ thống cập nhật "vị trí đang xem" (context) sang địa điểm mới, không thay đổi vị trí mặc định của người dùng (trừ khi người dùng chủ động chọn "đặt làm mặc định").  
5. Toàn bộ dữ liệu dự báo hiển thị (M2.3, M2.4, M2.5) được load lại theo địa điểm mới.  
6. Hệ thống có thể lưu lại lịch sử tìm kiếm gần đây để hiển thị gợi ý nhanh cho lần sau.

**Quy tắc nghiệp vụ:**

* Kết quả tìm kiếm cần rõ ràng phân biệt cấp hành chính (VD: "Ba Đình, Hà Nội" khác "Ba Đình, tỉnh khác" nếu trùng tên) để tránh chọn nhầm.  
* Giới hạn số lượng địa điểm đã xem gần đây được lưu và hiển thị (ví dụ tối đa 5–10).

**Luồng ngoại lệ:**

* Không tìm thấy kết quả khớp: hiển thị "Không tìm thấy địa điểm phù hợp".  
* Địa điểm hợp lệ nhưng thiếu dữ liệu dự báo: hiển thị thông báo thiếu dữ liệu, không chặn thao tác chọn.

**Output:** Danh sách dự báo tương ứng địa điểm được chọn, "vị trí đang xem" trong phiên được cập nhật.

**Dữ liệu liên quan:** `AdministrativeBoundary`, `UserSearchHistory` (userId, mã vùng, thời điểm tìm kiếm).

---

### **M2.3 – Hiển thị dự báo theo giờ trong ngày**

**Mục đích:** Cho người dùng theo dõi diễn biến thời tiết chi tiết theo từng khung giờ trong ngày tại vị trí đã chọn.

**Actor:** Tất cả người dùng.

**Input:** Vị trí hiện tại đang xem (từ M2.1/M2.2), ngày cần xem (mặc định là ngày hiện tại).

**Luồng xử lý chính:**

1. Hệ thống gọi API lấy dữ liệu dự báo theo giờ (hourly forecast) của vị trí đang chọn, cho khoảng thời gian còn lại của ngày hiện tại (hoặc 24h/48h tới, cần xác nhận độ dài).  
2. Hệ thống hiển thị dữ liệu dạng danh sách/timeline theo giờ, mỗi mốc giờ gồm: nhiệt độ, độ ẩm, lượng mưa (hoặc xác suất mưa), trạng thái mây, tốc độ gió, hướng gió, áp suất, chỉ số UV, tầm nhìn.  
3. Người dùng có thể cuộn ngang/dọc qua timeline để xem các khung giờ khác nhau.  
4. Khung giờ hiện tại (gần nhất với thời điểm thực) được đánh dấu nổi bật.

**Quy tắc nghiệp vụ:**

* Cần thống nhất độ dài của "dự báo theo giờ" là bao nhiêu giờ tới (24h/48h/72h) — cần xác nhận với sản phẩm.  
* Múi giờ hiển thị phải theo múi giờ địa phương của vị trí được chọn (GMT+7 cho toàn bộ Việt Nam, nhưng vẫn nên xử lý tường minh để tránh lỗi khi mở rộng phạm vi).  
* Nếu một số chỉ số không có ở độ phân giải theo giờ (ví dụ UV chỉ có ban ngày), cần hiển thị hợp lý (VD: "--" vào ban đêm cho UV) thay vì 0 gây hiểu nhầm.

**Luồng ngoại lệ:**

* Không có dữ liệu dự báo giờ cho vị trí: hiển thị thông báo, gợi ý xem dự báo theo ngày (M2.4) thay thế.

**Output:** Timeline dự báo theo giờ tại vị trí đã chọn.

**Dữ liệu liên quan:** `HourlyForecast` (mã vùng, thời điểm (giờ), các chỉ số khí tượng).

---

### **M2.4 – Hiển thị dự báo 7 hoặc 10 ngày tiếp theo**

**Mục đích:** Giúp người dùng theo dõi xu hướng thời tiết trong tuần/10 ngày tới tại vị trí đã chọn.

**Actor:** Tất cả người dùng.

**Input:** Vị trí hiện tại đang xem, 8 ngày gần nhất.

**Luồng xử lý chính:**

1. Hệ thống gọi API lấy dữ liệu dự báo theo ngày (daily forecast) cho vị trí đang chọn, trong khoảng số ngày cấu hình.  
2. Với mỗi ngày, hệ thống tổng hợp/hiển thị: biểu tượng/trạng thái thời tiết đại diện trong ngày, nhiệt độ cao nhất – thấp nhất, xác suất mưa, độ ẩm trung bình, xu hướng gió (tốc độ/hướng đại diện).  
3. Hiển thị dạng danh sách theo ngày, cho phép click vào 1 ngày để xem chi tiết hơn (có thể điều hướng sang dạng dữ liệu theo giờ của ngày đó nếu có, hoặc mở rộng thông tin ngày đó).

**Quy tắc nghiệp vụ:**

* Cần làm rõ nguồn/độ tin cậy dữ liệu dự báo càng xa hiện tại càng giảm — cân nhắc hiển thị mức độ tin cậy (confidence) nếu mô hình AI cung cấp được, hoặc ít nhất ghi chú "dự báo xa có sai số cao hơn".  
* Trạng thái thời tiết đại diện trong ngày cần có quy tắc tổng hợp rõ ràng từ dữ liệu theo giờ (ví dụ: trạng thái xuất hiện nhiều nhất, hoặc trạng thái vào khung giờ ban ngày).

**Luồng ngoại lệ:**

* Model dự báo chỉ hỗ trợ tối đa ít hơn số ngày yêu cầu hiển thị đủ 8 ngày có dữ liệu, thông báo rõ giới hạn.

**Output:** Danh sách dự báo tổng quan theo từng ngày trong khoảng thời gian đã chọn.

**Dữ liệu liên quan:** `DailyForecast` (mã vùng, ngày, nhiệt độ max/min, xác suất mưa, độ ẩm, gió, trạng thái đại diện).

---

### **M2.5 – Đối chiếu dữ liệu thời tiết ngày trước đó**

**Mục đích:** Cho phép người dùng so sánh dữ liệu thời tiết thực tế (quan trắc) của ngày hôm trước với dữ liệu hiện tại tại cùng vị trí, để nhận biết xu hướng thay đổi.

**Actor:** Tất cả người dùng.

**Input:** Vị trí hiện tại đang xem.

**Luồng xử lý chính:**

1. Hệ thống gọi API lấy dữ liệu quan trắc thực tế (observed data) của ngày liền trước tại vị trí đang chọn (không phải dữ liệu dự báo, mà dữ liệu đã ghi nhận thực tế).  
2. Hệ thống hiển thị dữ liệu này cạnh (song song) với dữ liệu hiện tại/dự báo hôm nay, theo từng chỉ số tương ứng (nhiệt độ, độ ẩm, lượng mưa, gió...).  
3. Có thể hiển thị thêm chênh lệch (delta) và chiều xu hướng (tăng/giảm) giữa 2 mốc.

**Quy tắc nghiệp vụ:**

* Dữ liệu "ngày trước đó" phải là dữ liệu quan trắc thực tế đã được hệ thống ghi nhận (không phải dữ liệu dự báo trước đó của ngày hôm qua) — cần đảm bảo pipeline dữ liệu có lưu lịch sử quan trắc theo vùng.  
* Nếu vị trí không có trạm quan trắc/dữ liệu lịch sử, cần thông báo rõ thay vì hiển thị sai lệch hoặc trống không giải thích.

**Luồng ngoại lệ:**

* Không có dữ liệu quan trắc ngày hôm trước cho vị trí: ẩn phần đối chiếu, hiển thị ghi chú "Chưa có dữ liệu đối chiếu cho khu vực này".

**Output:** Bảng/khối so sánh dữ liệu hôm nay và hôm qua theo từng chỉ số, kèm xu hướng thay đổi.

**Dữ liệu liên quan:** `ObservedWeatherHistory` (mã vùng, ngày, các chỉ số thực đo).

---

## **MODULE 3: DỰ BÁO THỜI TIẾT THEO THIẾT LẬP CÁ NHÂN (MÔ PHỎNG "WHAT-IF")**

> Module dành chủ yếu cho vai trò **nhà nghiên cứu khí tượng** (và quản trị viên), phục vụ thử nghiệm giả thuyết bằng AI.

### **M3.1 – Thiết lập kịch bản thời tiết giả định**

**Mục đích:** Cho phép nhà nghiên cứu tạo kịch bản "what-if" bằng cách điều chỉnh thủ công các chỉ số khí tượng của một khu vực, từ đó AI dự đoán khả năng thay đổi thời tiết trong 24 giờ tiếp theo.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên.

**Input:**

* Khu vực/vùng áp dụng kịch bản (chọn từ M3.2 hoặc khoanh vẽ trực tiếp theo M3.6).  
* Các chỉ số khí tượng được điều chỉnh và giá trị mới (VD: tăng nhiệt độ \+3°C, giảm áp suất \-5hPa, tăng độ ẩm \+10%...).  
* Mốc thời gian bắt đầu áp dụng kịch bản (mặc định \= thời điểm hiện tại).

**Luồng xử lý chính:**

1. Người dùng chọn vùng áp dụng kịch bản.  
2. Hệ thống hiển thị giá trị hiện tại (baseline) của các chỉ số khí tượng tại vùng đó làm mốc tham chiếu.  
3. Người dùng điều chỉnh giá trị 1 hoặc nhiều chỉ số (qua slider/input số).  
4. Người dùng đặt tên kịch bản (tùy chọn) và nhấn "Chạy mô phỏng".  
5. Hệ thống đóng gói yêu cầu (baseline data \+ tham số điều chỉnh \+ vùng áp dụng \+ thời điểm) gửi tới dịch vụ AI mô phỏng.  
6. Dịch vụ AI trả về kết quả dự đoán diễn biến thời tiết trong 24 giờ tiếp theo cho vùng bị ảnh hưởng (có thể lan ra các vùng lân cận theo mô hình vật lý/khí tượng).  
7. Hệ thống lưu lại phiên mô phỏng (liên kết M3.4) và điều hướng người dùng sang màn hình kết quả (M3.3).

**Quy tắc nghiệp vụ:**

* Cần định nghĩa rõ danh sách các chỉ số được phép điều chỉnh và khoảng giá trị hợp lệ cho từng chỉ số (validation range) để tránh input phi thực tế (VD: độ ẩm không vượt quá 100%).  
* Cần xử lý trường hợp mô hình AI xử lý mất thời gian (bất đồng bộ): hiển thị trạng thái "đang xử lý" và thông báo/khóa khi hoàn tất, tránh chặn giao diện.  
* Giới hạn số lượng kịch bản chạy đồng thời theo từng người dùng (tránh quá tải hệ thống AI) — cần thống nhất với đội AI/hạ tầng.

**Luồng ngoại lệ:**

* Dịch vụ AI lỗi/timeout: thông báo lỗi rõ ràng, cho phép thử lại, không mất dữ liệu đầu vào người dùng đã nhập.  
* Tham số vượt ngưỡng hợp lệ: chặn submit, hiển thị lỗi validate ngay tại input.

**Output:** Một phiên mô phỏng (simulation session) được tạo, kết quả dự đoán 24h được trả về và hiển thị.

**Dữ liệu liên quan:** `SimulationScenario` (id, tên, người tạo, vùng áp dụng, tham số điều chỉnh, baseline, thời điểm tạo, trạng thái), `SimulationResult`.

---

### **M3.2 – Phân vùng khí tượng trên bản đồ mô phỏng**

**Mục đích:** Cho phép làm việc với các vùng có đặc điểm khí tượng tương đồng (khác với ranh giới hành chính) để mô phỏng bám sát thực tế khí tượng hơn.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên.

**Input:** Danh mục các vùng khí tượng đã định nghĩa sẵn (Bắc Bộ, Trung Bộ, Nam Trung Bộ, miền núi phía Bắc, trung du, ven biển...).

**Luồng xử lý chính:**

1. Khi vào màn hình thiết lập kịch bản (M3.1), hệ thống hiển thị lớp ranh giới các vùng khí tượng trên bản đồ (khác màu/kiểu với ranh giới hành chính).  
2. Người dùng chọn 1 hoặc nhiều vùng khí tượng làm phạm vi áp dụng kịch bản.  
3. Hệ thống dùng vùng khí tượng đã chọn làm cơ sở để: (a) lấy baseline dữ liệu, (b) xác định phạm vi áp dụng thay đổi tham số, (c) làm input ngữ cảnh không gian cho model AI.

**Quy tắc nghiệp vụ:**

* Danh mục và ranh giới vùng khí tượng cần được định nghĩa và duy trì như một bộ dữ liệu tham chiếu chuẩn (do đội khí tượng/nghiên cứu cung cấp), không tự sinh ra ở tầng ứng dụng.  
* Một khu vực hành chính có thể thuộc/giao với nhiều vùng khí tượng — cần cơ chế ánh xạ (mapping) rõ ràng giữa `AdministrativeBoundary` và `MeteorologicalZone`.

**Luồng ngoại lệ:**

* Chưa có dữ liệu ranh giới cho 1 vùng khí tượng nào đó: ẩn vùng đó khỏi danh sách lựa chọn cho tới khi có dữ liệu.

**Output:** Vùng khí tượng được chọn làm phạm vi áp dụng cho kịch bản mô phỏng.

**Dữ liệu liên quan:** `MeteorologicalZone` (mã vùng, tên, hình học địa lý, mô tả đặc trưng).

---

### **M3.3 – Hiển thị bản đồ kết quả mô phỏng**

**Mục đích:** Trực quan hóa kết quả AI dưới dạng bản đồ thay vì chỉ bảng số liệu, phục vụ mục tiêu Digital Twin.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên (và người dùng khác nếu được chia sẻ kết quả – cần xác nhận phạm vi chia sẻ).

**Input:** Kết quả mô phỏng (`SimulationResult`) từ M3.1 (dựa trên `simulationId`).

**Luồng xử lý chính:**

1. Sau khi mô phỏng hoàn tất (hoặc khi người dùng mở lại một phiên đã lưu — liên kết M3.4), hệ thống lấy dữ liệu kết quả theo `simulationId`.  
2. Hệ thống render bản đồ hiển thị các vùng bị ảnh hưởng theo kịch bản, dùng kiểu hiển thị tương tự heatmap/overlay (tái sử dụng cơ chế ở M1.5) nhưng dữ liệu là kết quả dự đoán thay vì dữ liệu quan trắc thực.  
3. Người dùng có thể tua theo mốc thời gian trong 24h dự đoán (timeline slider) để xem diễn biến thay đổi theo từng giờ.  
4. Người dùng có thể click vào một khu vực trên bản đồ kết quả để xem chi tiết số liệu dự đoán tại khu vực đó (tái sử dụng cơ chế M1.4).

**Quy tắc nghiệp vụ:**

* Cần phân biệt rõ ràng trực quan (màu sắc/nhãn/khung viền...) giữa "bản đồ dữ liệu thực tế" (Module 1\) và "bản đồ kết quả mô phỏng giả định" (Module 3\) để người dùng không nhầm lẫn dữ liệu giả định là dữ liệu thật.  
* Kết quả cần gắn rõ: thuộc kịch bản nào, chạy lúc nào, bởi ai.

**Luồng ngoại lệ:**

* Mô phỏng chưa hoàn tất (đang xử lý): hiển thị trạng thái loading/tiến trình thay vì bản đồ trống.  
* Mô phỏng lỗi: hiển thị thông báo lỗi và không hiển thị bản đồ kết quả rỗng gây hiểu nhầm.

**Output:** Bản đồ trực quan thể hiện kết quả dự đoán 24h theo kịch bản, có thể tua theo thời gian.

**Dữ liệu liên quan:** `SimulationResult` (simulationId, mốc giờ dự đoán, vùng, các chỉ số dự đoán).

---

### **M3.4 – Lưu và đánh số phiên mô phỏng**

**Mục đích:** Lưu lại từng lần chạy mô phỏng để người dùng mở lại, kiểm tra hoặc so sánh sau này; đảm bảo khả năng truy vết theo từng giả thuyết nghiên cứu.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên.

**Input:** Không cần thao tác riêng — được tự động thực hiện mỗi khi có kịch bản được chạy ở M3.1.

**Luồng xử lý chính:**

1. Mỗi khi một kịch bản được chạy thành công, hệ thống tự sinh một mã phiên (`sessionCode`) duy nhất, tăng dần hoặc theo quy tắc định danh rõ ràng (VD: `SIM-2026-0001`).  
2. Hệ thống lưu đầy đủ: tham số đầu vào, baseline, kết quả đầu ra, người thực hiện, thời điểm thực hiện, trạng thái (đang chạy/hoàn tất/lỗi).  
3. Cung cấp màn hình "Danh sách phiên mô phỏng" cho phép người dùng xem lại các phiên đã chạy (của cá nhân, và/hoặc toàn hệ thống tùy quyền), lọc theo thời gian/vùng/người tạo.  
4. Người dùng có thể click vào 1 phiên để mở lại toàn bộ chi tiết (điều hướng sang M3.3 với dữ liệu đã lưu).  
5. Cho phép đặt tên/ghi chú mô tả cho từng phiên để dễ quản lý.

**Quy tắc nghiệp vụ:**

* Phiên mô phỏng cần bất biến (immutable) sau khi hoàn tất — không cho sửa lại tham số của phiên cũ, muốn thử biến thể khác phải tạo phiên mới (đảm bảo tính truy vết khoa học).  
* Cần xác định chính sách lưu trữ lâu dài/dọn dẹp (retention policy) cho các phiên mô phỏng theo thời gian, tránh phình dữ liệu.  
* Cần xác định quyền xem: người dùng chỉ xem được phiên của mình, hay nhà nghiên cứu có thể xem chung của cả nhóm/hệ thống (liên quan Module 6 – phân quyền).

**Luồng ngoại lệ:**

* Lưu phiên thất bại (lỗi hệ thống): kết quả mô phỏng vẫn hiển thị cho người dùng ngay tại thời điểm đó, nhưng cảnh báo "không lưu được phiên, kết quả sẽ mất sau khi rời trang".

**Output:** Danh sách các phiên mô phỏng có thể tra cứu, mở lại.

**Dữ liệu liên quan:** `SimulationSession` (sessionCode, scenarioId, createdBy, createdAt, status, note).

---

### **M3.5 – So sánh kết quả mô phỏng với quan trắc thực tế**

**Mục đích:** Đánh giá độ chính xác của mô phỏng AI sau khi có dữ liệu thực tế tương ứng, phục vụ vòng phản hồi cải thiện mô hình.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên.

**Input:** Một phiên mô phỏng đã hoàn tất và đã "đến hạn" (đã qua đủ 24h kể từ thời điểm mô phỏng, để có đủ dữ liệu quan trắc thực tế đối chiếu).

**Luồng xử lý chính:**

1. Người dùng mở một phiên mô phỏng đã lưu (từ M3.4), chọn "So sánh với thực tế".  
2. Hệ thống kiểm tra đã có đủ dữ liệu quan trắc thực tế (`ObservedWeatherHistory`) tương ứng khoảng thời gian & vùng của phiên mô phỏng đó chưa.  
3. Nếu có, hệ thống hiển thị song song: kết quả dự đoán theo từng mốc giờ vs. dữ liệu thực đo cùng mốc giờ, theo từng chỉ số.  
4. Hệ thống tính toán và hiển thị độ lệch (sai số) giữa dự đoán và thực tế (VD: chênh lệch tuyệt đối, phần trăm sai số) theo từng chỉ số/mốc giờ.  
5. (Tùy chọn nâng cao) Hệ thống tổng hợp chỉ số đánh giá độ chính xác tổng thể của phiên (VD: MAE, RMSE) để phục vụ đánh giá chất lượng model.

**Quy tắc nghiệp vụ:**

* Việc so sánh chỉ khả dụng khi đã đủ dữ liệu quan trắc thực tế tương ứng — cần có cơ chế đánh dấu trạng thái "sẵn sàng so sánh" cho từng phiên.  
* Kết quả so sánh/đánh giá này nên được lưu trữ để liên kết với thông tin phiên bản model AI đã dùng (liên quan M5.4), phục vụ đánh giá tác động khi đổi model.

**Luồng ngoại lệ:**

* Chưa đủ dữ liệu thực tế để so sánh: hiển thị "Chưa đủ dữ liệu thực tế để đối chiếu, vui lòng quay lại sau".  
* Vùng mô phỏng không có trạm quan trắc tương ứng: thông báo không thể đối chiếu cho vùng này.

**Output:** Bảng/biểu đồ so sánh dự đoán vs. thực tế và các chỉ số sai số.

**Dữ liệu liên quan:** `SimulationEvaluation` (simulationId, chỉ số, giờ, giá trị dự đoán, giá trị thực tế, sai số).

---

### **M3.6 – Vẽ vùng và điều chỉnh chỉ số trực tiếp trên bản đồ**

**Mục đích:** Cho phép thiết lập kịch bản một cách trực quan (khoanh vùng trực tiếp trên bản đồ) thay vì chỉ nhập tham số qua biểu mẫu.

**Actor:** Nhà nghiên cứu khí tượng, Quản trị viên.

**Input:** Thao tác vẽ trên bản đồ (khoanh vùng tự do/polygon), hoặc chọn nhiều tỉnh, hoặc đánh dấu điểm/khu vực cụ thể.

**Luồng xử lý chính:**

1. Người dùng chọn công cụ vẽ vùng trên bản đồ mô phỏng (polygon tự do, chọn nhiều tỉnh bằng click, hoặc marker điểm \+ bán kính ảnh hưởng).  
2. Hệ thống ghi nhận hình học vùng được vẽ/chọn (danh sách tọa độ polygon hoặc danh sách mã tỉnh).  
3. Hệ thống hiển thị panel điều chỉnh chỉ số ngay tại chỗ (inline) gắn với vùng vừa chọn — cho phép chỉnh nhanh các chỉ số (nhiệt độ, áp suất, độ ẩm, gió...) bằng slider/input.  
4. Vùng vẽ này được dùng làm `targetArea` khi gửi yêu cầu chạy mô phỏng (liên kết trực tiếp tới M3.1 bước 5), thay thế hoặc bổ sung cho cách chọn vùng khí tượng có sẵn (M3.2).  
5. Cho phép vẽ/chỉnh nhiều vùng với tham số khác nhau trong cùng 1 kịch bản (nếu yêu cầu hỗ trợ đa vùng).

**Quy tắc nghiệp vụ:**

* Vùng vẽ tự do cần được kiểm tra hợp lệ về mặt hình học (không tự cắt, không rỗng, nằm trong phạm vi lãnh thổ hỗ trợ) trước khi cho submit.  
* Cần giới hạn độ phức tạp của polygon (số đỉnh tối đa) để đảm bảo hiệu năng xử lý phía AI/backend.  
* Nếu cho phép nhiều vùng với tham số riêng biệt trong 1 kịch bản, cần định nghĩa rõ cấu trúc dữ liệu gửi lên AI (danh sách vùng \+ tham số theo từng vùng) và cách AI xử lý ảnh hưởng qua lại giữa các vùng.

**Luồng ngoại lệ:**

* Vùng vẽ không hợp lệ (tự cắt, nằm ngoài lãnh thổ): chặn submit, hiển thị lỗi ngay trên bản đồ.  
* Người dùng vẽ nhầm: cho phép undo/xóa vùng vừa vẽ trước khi submit.

**Output:** Vùng địa lý tùy chỉnh kèm tham số điều chỉnh, sẵn sàng làm input cho M3.1.

**Dữ liệu liên quan:** `CustomDrawnArea` (hình học polygon hoặc danh sách mã tỉnh, tham số điều chỉnh gắn kèm).

---

## **MODULE 4: GIAO DIỆN CHATBOT**

**Trạng thái:** Tạm hoãn — chưa chốt ý tưởng nghiệp vụ. Không đưa vào phạm vi triển khai ở giai đoạn hiện tại. Sẽ bổ sung đặc tả khi có yêu cầu cụ thể.

---

## **MODULE 5: QUẢN LÝ DỮ LIỆU VÀ AI**

### **M5.1 – Theo dõi dữ liệu khí tượng đầu vào**

**Mục đích:** Cho phép quản trị viên/nhà nghiên cứu xem dữ liệu thô (bảng, text, hình ảnh) mà hệ thống thu thập từ các nguồn khí tượng, phục vụ kiểm soát chất lượng dữ liệu trước khi đưa vào dự báo/mô phỏng AI.

**Actor:** Quản trị viên, Nhà nghiên cứu khí tượng.

**Input:** Không bắt buộc — mặc định hiển thị dữ liệu mới nhất thu thập được; có thể có tham số lọc nhanh (nguồn, loại dữ liệu).

**Luồng xử lý chính:**

1. Hệ thống liệt kê các bản ghi dữ liệu khí tượng đã thu thập gần nhất, theo dạng phù hợp với loại dữ liệu:  
   * Dữ liệu dạng bảng (số liệu quan trắc/dự báo dạng cấu trúc).  
   * Dữ liệu dạng văn bản (bản tin/cảnh báo thời tiết dạng text từ nguồn cung cấp).  
   * Dữ liệu dạng hình ảnh (ảnh vệ tinh/radar).  
2. Với mỗi bản ghi, hiển thị metadata: nguồn dữ liệu, thời điểm thu thập, khu vực áp dụng, trạng thái xử lý (đã nạp vào hệ thống / lỗi / đang chờ xử lý).  
3. Cho phép xem chi tiết từng bản ghi (mở rộng bảng, xem ảnh phóng to, đọc toàn văn bản tin).

**Quy tắc nghiệp vụ:**

* Cần pipeline thu thập dữ liệu (ETL/ingestion) ghi log rõ ràng trạng thái từng lần thu thập (thành công/thất bại/một phần) để hiển thị đúng ở màn hình này.  
* Dữ liệu ảnh vệ tinh/radar thường dung lượng lớn — cần chiến lược lưu trữ và hiển thị thumbnail/ảnh nén để không ảnh hưởng hiệu năng tải trang.

**Luồng ngoại lệ:**

* Nguồn dữ liệu không phản hồi trong lần thu thập gần nhất: bản ghi được đánh dấu trạng thái lỗi kèm lý do (nếu có), không ẩn khỏi danh sách để đảm bảo tính minh bạch giám sát.

**Output:** Danh sách/bảng dữ liệu khí tượng đầu vào kèm trạng thái, có thể xem chi tiết từng bản ghi.

**Dữ liệu liên quan:** `RawWeatherIngestion` (id, nguồn, loại dữ liệu, thời điểm thu thập, khu vực, trạng thái, đường dẫn/nội dung dữ liệu).

---

### **M5.2 – Tra cứu dữ liệu theo khoảng thời gian và khu vực**

**Mục đích:** Cho phép lọc dữ liệu khí tượng theo nhiều tiêu chí để phục vụ tra cứu, kiểm chứng khi phân tích nguyên nhân của một kết quả dự báo.

**Actor:** Quản trị viên, Nhà nghiên cứu khí tượng.

**Input:** Bộ lọc gồm: khoảng thời gian (từ ngày – đến ngày, hoặc từ giờ – đến giờ), khu vực (1 hoặc nhiều vùng hành chính/khí tượng), nguồn dữ liệu, loại chỉ số (nhiệt độ, mưa, gió...).

**Luồng xử lý chính:**

1. Người dùng thiết lập các tiêu chí lọc trên form/bộ lọc.  
2. Hệ thống validate tính hợp lệ của bộ lọc (VD: ngày bắt đầu phải trước ngày kết thúc; khoảng thời gian không vượt quá giới hạn cho phép để tránh truy vấn quá nặng).  
3. Hệ thống truy vấn dữ liệu theo bộ lọc, trả về kết quả dạng bảng (có phân trang nếu dữ liệu lớn).  
4. Người dùng có thể tinh chỉnh lại bộ lọc và tra cứu lại nhiều lần.  
5. Kết quả tra cứu là input cho chức năng xuất Excel (M5.3).

**Quy tắc nghiệp vụ:**

* Cần định nghĩa giới hạn tối đa của khoảng thời gian/số bản ghi trả về trong 1 lần tra cứu để đảm bảo hiệu năng (và cảnh báo người dùng nếu bộ lọc trả về quá nhiều dữ liệu).  
* Bộ lọc theo khu vực nên hỗ trợ cả theo đơn vị hành chính (Module 1/2) lẫn vùng khí tượng (Module 3\) tùy ngữ cảnh sử dụng.

**Luồng ngoại lệ:**

* Không có dữ liệu khớp bộ lọc: hiển thị "Không có dữ liệu phù hợp với điều kiện tra cứu", không lỗi hệ thống.

**Output:** Bảng dữ liệu kết quả theo bộ lọc.

**Dữ liệu liên quan:** Kết hợp `RawWeatherIngestion`, `WeatherGridData`, `ObservedWeatherHistory` tùy loại dữ liệu.

---

### **M5.3 – Xuất dữ liệu khí tượng ra Excel**

**Mục đích:** Cho phép người dùng xuất dữ liệu đang xem/theo bộ lọc ra file Excel để phục vụ báo cáo, lưu trữ, phân tích ngoại tuyến.

**Actor:** Quản trị viên, Nhà nghiên cứu khí tượng.

**Input:** Kết quả tra cứu hiện tại (từ M5.2) hoặc toàn bộ dữ liệu đang hiển thị trên màn hình.

**Luồng xử lý chính:**

1. Người dùng nhấn nút "Xuất Excel" tại màn hình tra cứu/theo dõi dữ liệu.  
2. Hệ thống lấy đúng tập dữ liệu đang được lọc/hiển thị tại thời điểm bấm xuất (không xuất dữ liệu ngoài phạm vi đang xem).  
3. Hệ thống sinh file Excel (.xlsx) với cấu trúc cột rõ ràng tương ứng các trường dữ liệu, có thể chia sheet theo loại dữ liệu nếu xuất nhiều loại cùng lúc.  
4. Hệ thống trả về file cho người dùng tải về (download trực tiếp, hoặc xử lý bất đồng bộ \+ thông báo khi file sẵn sàng nếu dữ liệu lớn).

**Quy tắc nghiệp vụ:**

* Cần giới hạn số dòng tối đa cho phép xuất trong 1 lần (đảm bảo hiệu năng, tránh timeout) — nếu vượt ngưỡng, xử lý bất đồng bộ (generate job \+ thông báo khi xong) thay vì đồng bộ.  
* File xuất cần có tiêu đề cột dễ hiểu, đơn vị đo rõ ràng, và nên có 1 sheet/khu vực ghi rõ điều kiện bộ lọc đã dùng để tra cứu (phục vụ truy vết báo cáo).

**Luồng ngoại lệ:**

* Không có dữ liệu để xuất: vô hiệu hóa nút xuất hoặc thông báo "Không có dữ liệu để xuất".  
* Lỗi khi sinh file: thông báo lỗi, cho phép thử lại.

**Output:** File Excel (.xlsx) chứa dữ liệu khí tượng theo phạm vi đang xem/lọc.

**Dữ liệu liên quan:** Tái sử dụng dữ liệu từ M5.2; `ExportJob` (nếu xử lý bất đồng bộ: id, người yêu cầu, trạng thái, đường dẫn file kết quả).

---

### **M5.4 – Quản lý và hiển thị phiên bản model AI**

**Mục đích:** Cho phép xem model AI nào đang được sử dụng, trạng thái của model và lịch sử cập nhật phiên bản, phục vụ truy vết kết quả AI.

**Actor:** Quản trị viên (xem/quản lý), Nhà nghiên cứu khí tượng (xem).

**Input:** Không bắt buộc — mặc định hiển thị model đang active; có thể lọc theo loại model (model dự báo / model mô phỏng what-if) nếu hệ thống dùng nhiều model cho các mục đích khác nhau.

**Luồng xử lý chính:**

1. Hệ thống hiển thị danh sách model AI hiện có, mỗi model gồm: tên/mã phiên bản, mục đích sử dụng (dự báo thời tiết / mô phỏng what-if), trạng thái (đang active / đã ngừng dùng / đang thử nghiệm), thời điểm triển khai.  
2. Hiển thị lịch sử các phiên bản đã từng được sử dụng (version history) theo thời gian, kèm ghi chú thay đổi (changelog) nếu có.  
3. (Nếu có quyền quản trị) Cho phép quản trị viên chuyển đổi model đang active (kích hoạt phiên bản khác) — thao tác này cần xác nhận rõ ràng do ảnh hưởng lớn tới toàn hệ thống.  
4. Mỗi kết quả dự báo/mô phỏng sinh ra trong hệ thống (Module 1, 2, 3\) nên lưu kèm tham chiếu tới phiên bản model đã dùng để tạo ra kết quả đó — phục vụ truy vết khi cần đánh giá lại (liên kết M3.5).

**Quy tắc nghiệp vụ:**

* Việc đổi model active là thao tác nhạy cảm — cần giới hạn chỉ Quản trị viên mới được thực hiện, có xác nhận (confirm) và ghi log thao tác (liên kết M6.6).  
* Cần phân biệt rõ model dùng cho dự báo thời tiết thông thường (Module 1/2) và model dùng cho mô phỏng what-if (Module 3\) nếu đây là 2 model khác nhau.

**Luồng ngoại lệ:**

* Chuyển đổi model thất bại (model mới lỗi/không khả dụng): hệ thống giữ nguyên model đang active trước đó, thông báo lỗi rõ ràng, không để hệ thống ở trạng thái không có model active.

**Output:** Thông tin model AI đang dùng \+ lịch sử phiên bản.

**Dữ liệu liên quan:** `AIModelVersion` (id, tên, mục đích, trạng thái, thời điểm triển khai, changelog), liên kết tới `SimulationResult`/`DailyForecast`/`HourlyForecast` qua trường `modelVersionId`.

---

### **M5.5 – Quản lý nguồn dữ liệu khí tượng**

**Mục đích:** Theo dõi các nguồn dữ liệu đang được hệ thống sử dụng, bảo đảm dữ liệu phục vụ AI và bản đồ có nguồn gốc rõ ràng, ổn định, đúng phạm vi sử dụng.

**Actor:** Quản trị viên.

**Input:** Không bắt buộc khi xem danh sách; cần thông tin cấu hình khi thêm/sửa 1 nguồn dữ liệu (tên nguồn, loại dữ liệu cung cấp, phương thức kết nối/API, tần suất đồng bộ, phạm vi địa lý áp dụng).

**Luồng xử lý chính:**

1. Hệ thống hiển thị danh sách các nguồn dữ liệu khí tượng đang cấu hình (VD: nguồn quan trắc trạm mặt đất, nguồn ảnh vệ tinh, nguồn dữ liệu mô hình khí tượng số...), kèm trạng thái kết nối hiện tại (đang hoạt động/gián đoạn/ngừng dùng).  
2. Quản trị viên có thể thêm mới, chỉnh sửa cấu hình, hoặc tạm ngừng một nguồn dữ liệu.  
3. Hệ thống hiển thị lịch sử đồng bộ gần nhất của từng nguồn (thời điểm đồng bộ cuối, kết quả thành công/thất bại) — có thể tham chiếu tới dữ liệu ở M5.1.

**Quy tắc nghiệp vụ:**

* Mỗi bản ghi dữ liệu thu thập (`RawWeatherIngestion`) cần luôn gắn với 1 nguồn dữ liệu cụ thể (`sourceId`) để đảm bảo truy vết nguồn gốc.  
* Việc tạm ngừng một nguồn dữ liệu cần cảnh báo rõ tác động (những khu vực/loại chỉ số nào sẽ bị thiếu dữ liệu nếu ngừng nguồn này).  
* Thông tin kết nối nhạy cảm (API key, thông tin xác thực nguồn dữ liệu) cần được lưu trữ và hiển thị an toàn (ẩn/che một phần), không hiển thị dạng plain text trên giao diện.

**Luồng ngoại lệ:**

* Thêm/sửa nguồn dữ liệu với thông tin kết nối không hợp lệ: validate và báo lỗi trước khi lưu, có thể cung cấp chức năng "kiểm tra kết nối" (test connection) trước khi lưu chính thức.

**Output:** Danh sách nguồn dữ liệu khí tượng kèm trạng thái, có thể quản lý (thêm/sửa/tạm ngừng).

**Dữ liệu liên quan:** `WeatherDataSource` (id, tên, loại, phương thức kết nối, phạm vi áp dụng, trạng thái, lịch sử đồng bộ).

---

## **MODULE 6: QUẢN LÝ NGƯỜI DÙNG VÀ CÀI ĐẶT**

### **M6.1 – Cập nhật thông tin tài khoản người dùng**

**Mục đích:** Cho phép người dùng xem và cập nhật thông tin cá nhân, làm nền tảng cho cá nhân hóa, phân quyền và truy vết hoạt động.

**Actor:** Tất cả người dùng đã đăng nhập.

**Input:** Họ tên, email, số điện thoại, đơn vị công tác, thông tin liên hệ khác (cần xác nhận trường bắt buộc/không bắt buộc).

**Luồng xử lý chính:**

1. Người dùng vào màn hình "Thông tin tài khoản", hệ thống hiển thị dữ liệu hiện tại.  
2. Người dùng chỉnh sửa các trường cho phép và nhấn "Lưu".  
3. Hệ thống validate dữ liệu (định dạng email, định dạng số điện thoại...).  
4. Nếu email là định danh đăng nhập, cần có luồng xác thực bổ sung khi đổi email (gửi email xác nhận) trước khi áp dụng thay đổi.  
5. Hệ thống lưu thay đổi và ghi log thao tác (liên kết M6.6).

**Quy tắc nghiệp vụ:**

* Cần xác định trường nào là định danh duy nhất (unique) trong hệ thống (thường là email) và có validate trùng lặp khi đổi.  
* Với tài khoản có vai trò Nhà nghiên cứu/Quản trị viên, trường "đơn vị công tác" có thể là bắt buộc (liên quan tới việc cấp quyền/duyệt vai trò).

**Luồng ngoại lệ:**

* Email mới đã tồn tại trong hệ thống: báo lỗi, không cho lưu.  
* Người dùng thoát giữa chừng khi đang xác thực đổi email: giữ nguyên thông tin cũ cho tới khi xác thực hoàn tất.

**Output:** Thông tin tài khoản được cập nhật.

**Dữ liệu liên quan:** `UserProfile` (userId, họ tên, email, sđt, đơn vị công tác...).

---

### **M6.2 – Cập nhật mật khẩu tài khoản**

**Mục đích:** Cho phép người dùng đổi mật khẩu đăng nhập để bảo vệ tài khoản.

**Actor:** Tất cả người dùng đã đăng nhập.

**Input:** Mật khẩu hiện tại, mật khẩu mới, xác nhận mật khẩu mới.

**Luồng xử lý chính:**

1. Người dùng nhập mật khẩu hiện tại \+ mật khẩu mới (nhập 2 lần để xác nhận).  
2. Hệ thống xác thực mật khẩu hiện tại có đúng không.  
3. Hệ thống validate mật khẩu mới theo chính sách bảo mật (độ dài tối thiểu, kết hợp ký tự...).  
4. Nếu hợp lệ, hệ thống cập nhật mật khẩu mới (lưu dạng đã băm/hash, không lưu plain text).  
5. Hệ thống có thể yêu cầu đăng nhập lại trên các phiên/thiết bị khác sau khi đổi mật khẩu thành công (tùy chính sách bảo mật).  
6. Ghi log thao tác đổi mật khẩu (liên kết M6.6) — không ghi giá trị mật khẩu vào log.

**Quy tắc nghiệp vụ:**

* Mật khẩu hiện tại nhập sai quá số lần cho phép trong khoảng thời gian nhất định → tạm khóa thao tác đổi mật khẩu hoặc yêu cầu xác thực bổ sung (cần thống nhất chính sách chống brute-force).  
* Cần có chính sách độ mạnh mật khẩu tối thiểu rõ ràng, đặc biệt quan trọng với tài khoản Quản trị viên/Nhà nghiên cứu do có quyền cao (chạy mô phỏng, quản lý dữ liệu/AI).

**Luồng ngoại lệ:**

* Mật khẩu hiện tại sai: báo lỗi, không cho tiếp tục.  
* Mật khẩu mới không đạt chính sách bảo mật: báo lỗi cụ thể theo từng tiêu chí chưa đạt.

**Output:** Mật khẩu tài khoản được cập nhật thành công.

**Dữ liệu liên quan:** `UserCredential` (userId, password hash, thời điểm đổi gần nhất).

---

### **M6.3 – Quản lý vai trò người dùng**

**Mục đích:** Phân chia người dùng theo vai trò (người dùng phổ thông, nhà nghiên cứu khí tượng, quản trị viên) để đảm bảo thao tác đúng phạm vi nghiệp vụ và quyền hạn.

**Actor:** Quản trị viên (quản lý); các vai trò khác là đối tượng bị quản lý.

**Vai trò và phạm vi quyền tham chiếu (tổng hợp từ toàn bộ tài liệu):**

| Vai trò | Phạm vi quyền chính |
| ----- | ----- |
| Người dùng phổ thông | Xem bản đồ thời tiết (M1.x), xem dự báo theo vị trí (M2.x), quản lý tài khoản/cài đặt cá nhân (M6.1, M6.2, M6.4, M6.5) |
| Nhà nghiên cứu khí tượng | Toàn bộ quyền của người dùng phổ thông \+ thiết lập/chạy mô phỏng (M3.x) \+ xem dữ liệu & model AI (M5.1, M5.2, M5.3, M5.4 \- xem) |
| Quản trị viên | Toàn bộ quyền của nhà nghiên cứu \+ quản lý model AI (M5.4 \- quản lý), quản lý nguồn dữ liệu (M5.5), quản lý vai trò người dùng (M6.3), xem lịch sử thao tác toàn hệ thống (M6.6) |

**Luồng xử lý chính:**

1. Quản trị viên vào màn hình "Quản lý người dùng", xem danh sách người dùng kèm vai trò hiện tại.  
2. Quản trị viên có thể gán/thay đổi vai trò cho 1 người dùng cụ thể.  
3. Hệ thống áp dụng thay đổi ngay lập tức hoặc từ lần đăng nhập tiếp theo (cần thống nhất) và ghi log thao tác.  
4. Toàn bộ các chức năng ở Module 1–5 cần kiểm tra vai trò người dùng trước khi cho phép truy cập/thao tác (phân quyền ở tầng backend, không chỉ ẩn/hiện ở giao diện).

**Quy tắc nghiệp vụ:**

* Cần quyết định mô hình phân quyền: vai trò đơn (1 người dùng – 1 vai trò) hay đa vai trò (1 người dùng có thể có nhiều vai trò cùng lúc).  
* Cần có quy trình cấp vai trò Nhà nghiên cứu/Quản trị viên (tự đăng ký \+ được duyệt, hay chỉ do Quản trị viên gán thủ công) — hiện tài liệu gốc chưa nêu rõ, cần xác nhận thêm với sản phẩm.  
* Không cho phép tự hạ quyền/xóa quyền quản trị viên cuối cùng của hệ thống (tránh hệ thống không còn ai có quyền quản trị).

**Luồng ngoại lệ:**

* Quản trị viên cố gán vai trò cho chính mình để tự nâng quyền cao hơn phạm vi cho phép (nếu có nhiều cấp quản trị): cần ràng buộc theo chính sách phân quyền đã thống nhất.

**Output:** Vai trò người dùng được cập nhật, áp dụng cho việc kiểm soát truy cập trong toàn hệ thống.

**Dữ liệu liên quan:** `UserRole` (userId, role, ngày gán, người gán).

---

### **M6.4 – Thiết lập tùy chọn sử dụng hệ thống**

**Mục đích:** Cho phép người dùng cấu hình các tùy chọn cá nhân để cải thiện trải nghiệm và giảm thao tác lặp lại.

**Actor:** Tất cả người dùng đã đăng nhập.

**Input:** Vị trí mặc định, đơn vị đo (°C/°F, km/h hay m/s, mm...), ngôn ngữ hiển thị, kiểu thông báo ưu tiên, danh sách vị trí thường theo dõi.

**Luồng xử lý chính:**

1. Người dùng vào màn hình "Cài đặt", chỉnh sửa các tùy chọn.  
2. Hệ thống lưu lại các tùy chọn theo `userId`.  
3. Các tùy chọn này được áp dụng xuyên suốt hệ thống:  
   * Vị trí mặc định → dùng ở M2.1 khi không có định vị realtime.  
   * Đơn vị đo → áp dụng cho toàn bộ hiển thị số liệu ở Module 1, 2, 3\.  
   * Ngôn ngữ hiển thị → áp dụng cho toàn bộ giao diện.  
   * Vị trí thường theo dõi → dùng làm danh sách rút gọn để chuyển đổi nhanh giữa các địa điểm quan tâm (khác với lịch sử tìm kiếm ở M2.2).

**Quy tắc nghiệp vụ:**

* Danh sách "vị trí thường theo dõi" nên có giới hạn số lượng tối đa và cho phép sắp xếp/xóa.  
* Thay đổi đơn vị đo không làm thay đổi dữ liệu gốc lưu trữ (dữ liệu luôn lưu ở 1 đơn vị chuẩn, việc quy đổi chỉ diễn ra ở tầng hiển thị).

**Luồng ngoại lệ:**

* Không có gì đặc biệt; lưu ý validate các giá trị lựa chọn nằm trong danh sách cho phép (tránh giá trị rác).

**Output:** Tùy chọn cá nhân được lưu và áp dụng toàn hệ thống cho người dùng đó.

**Dữ liệu liên quan:** `UserPreference` (userId, vị trí mặc định, đơn vị đo, ngôn ngữ, danh sách vị trí theo dõi).

---

### **M6.5 – Cấu hình và nhận thông báo thời tiết**

**Mục đích:** Cho phép bật/tắt/tùy chỉnh các loại thông báo liên quan tới thời tiết, mô phỏng, dữ liệu và AI, đảm bảo thông tin quan trọng đến đúng người, đúng phạm vi, đúng thời điểm.

**Actor:** Tất cả người dùng đã đăng nhập (loại thông báo khả dụng tùy theo vai trò — VD thông báo về mô phỏng/AI chỉ có ý nghĩa với Nhà nghiên cứu/Quản trị viên).

**Input:** Danh mục loại thông báo và trạng thái bật/tắt cho từng loại, ví dụ:

* Cảnh báo thời tiết bất thường tại vị trí theo dõi (mưa lớn, nắng nóng, bão...).  
* Thông báo hoàn tất/lỗi phiên mô phỏng (M3.x).  
* Thông báo cập nhật phiên bản model AI (M5.4).  
* Thông báo liên quan trạng thái nguồn dữ liệu (M5.5) — dành cho Quản trị viên.

**Luồng xử lý chính:**

1. Người dùng vào màn hình "Thông báo", bật/tắt từng loại thông báo và (nếu có) chọn kênh nhận (trong ứng dụng/email...).  
2. Hệ thống lưu cấu hình theo `userId`.  
3. Khi có sự kiện tương ứng phát sinh trong hệ thống (VD: khu vực theo dõi có cảnh báo mưa lớn, hoặc mô phỏng của người dùng chạy xong), hệ thống kiểm tra cấu hình thông báo của người dùng đó trước khi gửi.  
4. Thông báo được hiển thị trong hệ thống (trung tâm thông báo) và/hoặc gửi qua kênh khác theo cấu hình.

**Quy tắc nghiệp vụ:**

* Cần định nghĩa rõ ngưỡng kích hoạt cảnh báo thời tiết bất thường (VD: lượng mưa \> X mm/giờ, nhiệt độ \> Y°C...) — đây là bộ quy tắc nghiệp vụ khí tượng cần đội chuyên môn cung cấp/xác nhận.  
* Thông báo cần liên kết rõ với vị trí/phạm vi mà người dùng quan tâm (dựa trên `UserPreference.watchedLocations` ở M6.4), tránh gửi tràn lan thông báo không liên quan.

**Luồng ngoại lệ:**

* Người dùng tắt toàn bộ thông báo: hệ thống không gửi bất kỳ thông báo nào nhưng vẫn cho phép xem lại lịch sử cảnh báo đã từng xảy ra trong ứng dụng nếu cần.

**Output:** Cấu hình thông báo được lưu; thông báo được gửi đúng theo cấu hình khi có sự kiện phù hợp.

**Dữ liệu liên quan:** `NotificationSetting` (userId, loại thông báo, bật/tắt, kênh nhận), `NotificationEvent` (loại, nội dung, đối tượng liên quan, thời điểm).

---

### **M6.6 – Theo dõi lịch sử thao tác tài khoản**

**Mục đích:** Ghi nhận và cho xem lại các thao tác quan trọng của người dùng, hỗ trợ bảo mật, kiểm tra sự cố, truy vết trách nhiệm khi thao tác với dữ liệu/model AI.

**Actor:** Người dùng (xem lịch sử thao tác của chính mình), Quản trị viên (xem lịch sử thao tác toàn hệ thống).

**Input:** Không bắt buộc; có thể có bộ lọc theo thời gian, loại thao tác, người thực hiện (với Quản trị viên).

**Luồng xử lý chính:**

1. Hệ thống ghi log (audit log) mỗi khi xảy ra các thao tác quan trọng, tối thiểu gồm: đăng nhập/đăng xuất, đổi thông tin tài khoản (M6.1), đổi mật khẩu (M6.2), thay đổi vai trò người dùng (M6.3), chạy/lưu kịch bản mô phỏng (M3.1, M3.4), thay đổi model AI đang active (M5.4), thêm/sửa/tạm ngừng nguồn dữ liệu (M5.5), xuất dữ liệu Excel (M5.3).  
2. Mỗi bản ghi log gồm: người thực hiện, loại thao tác, đối tượng bị tác động, thời điểm, kết quả (thành công/thất bại), và (nếu phù hợp) giá trị trước/sau thay đổi.  
3. Người dùng xem được lịch sử thao tác của chính mình; Quản trị viên xem được toàn bộ, có thể lọc/tìm kiếm.

**Quy tắc nghiệp vụ:**

* Log không được chứa dữ liệu nhạy cảm dạng plain text (mật khẩu, token...).  
* Cần chính sách lưu trữ log tối thiểu theo thời gian (retention) phù hợp yêu cầu kiểm toán/bảo mật của tổ chức.  
* Log cần bất biến (không cho sửa/xóa thủ công qua giao diện nghiệp vụ thông thường) để đảm bảo giá trị truy vết.

**Luồng ngoại lệ:**

* Không có.

**Output:** Danh sách lịch sử thao tác có thể tra cứu, lọc theo nhiều tiêu chí.

**Dữ liệu liên quan:** `AuditLog` (id, userId, action, targetEntity, targetId, timestamp, result, beforeValue, afterValue).

---

