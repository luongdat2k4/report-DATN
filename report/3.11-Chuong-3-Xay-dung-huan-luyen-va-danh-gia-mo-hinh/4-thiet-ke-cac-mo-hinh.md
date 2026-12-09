## 3.4. Thiết kế các mô hình

Bốn mô hình dùng chung quy ước đầu vào và đầu ra để có thể thay thế trong quá trình thực nghiệm và tích hợp. Khác biệt nằm ở cách khai thác quan hệ không gian, thời gian và tổ chức đặc trưng. Những cấu hình kiến trúc hiện có được tổng hợp tại Bảng 32.

**Bảng 32: Cấu hình kiến trúc của bốn mô hình mô phỏng**

| Mô hình | Cấu hình chính | Cách khai thác thông tin |
|---|---|---|
| U-Net | 32 kênh cơ sở, ba lần hạ mẫu | Tích chập đa mức và nối tắt giữa mã hóa, giải mã |
| Attention U-Net | U-Net cơ sở, hai khối Transformer, bốn đầu chú ý | Tích chập kết hợp chú ý trên toàn lưới đặc trưng tầng đáy |
| Swin U-Net | Chiều nhúng 48; số khối 2/2/2; số đầu chú ý 3/6/12; cửa sổ 4; patch 2 | Chú ý theo cửa sổ dịch chuyển và biểu diễn phân cấp |
| ConvLSTM | Hai tầng hồi quy, 64 kênh ẩn, hạ mẫu hệ số 2 | Cập nhật bộ nhớ trên chuỗi hai trạng thái bằng tích chập |

Các giá trị trong bảng là cấu hình khởi điểm đang khai báo, có thể thay đổi khi dò siêu tham số. Chúng chưa phải cấu hình thắng của một đợt so sánh đã hoàn tất.

### 3.4.1. Mô hình U-Net

U-Net được lựa chọn làm phương án tích chập cơ sở nhờ cấu trúc mã hóa–giải mã và các kết nối giữa hai nhánh [5]. Trong đồ án, đầu vào là trường khí tượng nhiều kênh và đầu ra là phần dư liên tục trên lưới. Vì vậy, lớp cuối thực hiện hồi quy theo biến, không sử dụng cách diễn giải xác suất phân lớp như bài toán phân đoạn ảnh.

Nhánh mã hóa tăng dần số kênh từ 32 lên 64, 128 và 256 qua ba mức hạ mẫu. Mỗi khối đặc trưng kết hợp hai phép tích chập 3 × 3, chuẩn hóa nhóm, kích hoạt SiLU và đường truyền dư. Phép tích chập có bước nhảy hai giảm kích thước không gian, trong khi số kênh tăng để lưu đặc trưng ở các mức trừu tượng khác nhau.

Nhánh giải mã nội suy song tuyến tính để khôi phục kích thước từng mức, giảm số kênh và ghép đặc trưng với nhánh mã hóa tương ứng. Các kết nối này đưa thông tin chi tiết ở độ phân giải cao sang phần tái tạo đầu ra. Cuối mạng, tích chập 1 × 1 ánh xạ đặc trưng thành phần dư của từng biến khí tượng.

Với lưới 141 × 161, đầu vào được đệm bằng giá trị biên thành 144 × 168 để phù hợp ba lần hạ mẫu. Lưới tầng đáy có kích thước 18 × 21. Sau giải mã, đầu ra được cắt về kích thước gốc. Lựa chọn này cho phép giữ nguyên miền địa lý thay vì bỏ bớt hàng hoặc cột để khớp kiến trúc.

### 3.4.2. Mô hình Attention U-Net

Tên Attention U-Net trong phạm vi đồ án chỉ biến thể U-Net bổ sung Transformer tại tầng đáy. Mô hình giữ nhánh tích chập và các kết nối của U-Net, sau đó bổ sung cơ chế self-attention để trao đổi thông tin giữa các vị trí trên lưới đặc trưng thu nhỏ. Đây là biến thể lai của dự án; tên gọi không hàm ý cài đặt cơ chế attention gate trên từng nhánh nối tắt.

Tại tầng đáy, đặc trưng được chuyển thành chuỗi vị trí và cộng mã hóa vị trí sin, cos theo hai chiều. Hai khối Transformer với bốn đầu chú ý xử lý chuỗi này trước khi chuyển về dạng lưới. Cơ chế attention được kế thừa từ cách biểu diễn truy vấn, khóa và giá trị trong Transformer [18]:

\[
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V.
\]

Trong đó, \(Q,K,V\) là các biểu diễn truy vấn, khóa và giá trị; \(d_k\) là số chiều khóa của mỗi đầu chú ý. Mỗi vị trí có thể tổng hợp thông tin từ các vị trí khác theo trọng số học được.

Đặt attention ở lưới 18 × 21 thay vì lưới gốc làm giảm số vị trí phải trao đổi. Nhánh tích chập tiếp tục xử lý chi tiết cục bộ, còn Transformer mở rộng khả năng phối hợp thông tin trên toàn tầng đáy. Cách kết hợp này là giả thuyết thiết kế cần đánh giá bằng thực nghiệm; nó chưa bảo đảm sai số thấp hơn U-Net thuần.

### 3.4.3. Mô hình Swin U-Net

Swin Transformer giới hạn self-attention trong các cửa sổ và dịch chuyển cách chia cửa sổ giữa các khối để trao đổi thông tin giữa các vùng [19]. Ý tưởng kết hợp Swin với cấu trúc chữ U được tham khảo từ Swin-Unet [20]. Phiên bản trong đồ án được điều chỉnh cho hồi quy khí tượng và có thêm nhánh tích chập nông để giữ thông tin gần độ phân giải gốc.

Đầu vào được chia thành patch kích thước 2 × 2 và nhúng vào không gian 48 chiều. Ba mức mã hóa có chiều đặc trưng 48, 96 và 192; mỗi mức có hai khối Swin với số đầu chú ý lần lượt là 3, 6 và 12. Cửa sổ chú ý có kích thước 4 × 4. Giữa các mức, các patch lân cận được hợp nhất để giảm độ phân giải và tăng chiều đặc trưng.

Nhánh giải mã mở rộng patch để khôi phục kích thước, ghép với đặc trưng từ nhánh mã hóa và tiếp tục xử lý bằng các khối Swin. Đặc trưng sau giải mã được nội suy về độ phân giải của nhánh nông, ghép hai nhánh và ánh xạ thành phần dư. Vì có các thành phần tích chập bổ sung, phiên bản này không được mô tả là bản sao nguyên trạng của kiến trúc Transformer thuần trong tài liệu tham khảo.

Với cấu hình hiện tại, kích thước đệm cần chia hết cho 32. Lưới 141 × 161 được đệm thành 160 × 192 rồi cắt về lưới gốc ở đầu ra. Chú ý theo cửa sổ là cơ sở để kiểm soát khối lượng tính toán; mức tiêu thụ bộ nhớ và tốc độ thực tế vẫn cần đo trên cùng môi trường với các mô hình còn lại.

### 3.4.4. Mô hình ConvLSTM

ConvLSTM đưa phép tích chập vào quá trình cập nhật trạng thái của LSTM để biểu diễn chuỗi dữ liệu không gian–thời gian [21]. Trong đồ án, hai trường khí tượng được xử lý theo thứ tự từ \(t-6h\) đến \(t\), thay vì chỉ ghép kênh và xử lý đồng thời như các mạng còn lại.

Mỗi khung được ghép thêm dữ liệu tĩnh và đặc trưng thời gian, sau đó hạ mẫu bằng tích chập để giảm kích thước không gian. Hai tầng ConvLSTM với 64 kênh ẩn cập nhật trạng thái ẩn và ô nhớ. Trạng thái cuối được nâng mẫu, ghép với khung hiện tại ở độ phân giải gốc và giải mã thành phần dư.

Bộ nhớ được khởi tạo lại khi xử lý một cửa sổ hai khung. Khi chạy nhiều bước, mô hình tiếp tục nhận cặp trạng thái gần nhất; thiết kế hiện tại không truyền nguyên bộ nhớ ẩn liên tục qua mọi lời gọi dự đoán. Chi tiết này xác định đúng phạm vi khả năng ghi nhớ của phiên bản được hiện thực.

ConvLSTM bổ sung một phương án hồi quy để đối chiếu với tích chập và attention. Cấu hình so sánh giới hạn tối đa hai seed, trong khi các kiến trúc khác tối đa ba seed. Sự khác biệt này cần ghi rõ khi đánh giá độ biến động và chi phí thực nghiệm.

### 3.4.5. Quy ước chung và phạm vi so sánh

Cả bốn kiến trúc đều trả phần dư chuẩn hóa và khởi tạo lớp cuối bằng không. Mô hình dùng cùng cách chuẩn hóa, cập nhật trạng thái và hoàn nguyên chỉ số khí tượng. Sau mỗi bước, trạng thái được giới hạn theo quy tắc của từng biến; điểm sương không vượt nhiệt độ, mưa không âm và các đại lượng phần trăm nằm trong miền cho phép.

Các giới hạn đầu ra giúp kiểm soát giá trị bất hợp lệ, nhưng không áp đặt đầy đủ các định luật bảo toàn của khí quyển. Khi phân tích tính ổn định, cần xem xét cả chất lượng dự đoán và ảnh hưởng của bước giới hạn; đầu ra nằm trong khoảng hợp lệ chưa đủ chứng minh mô hình học đúng động lực.

Số tham số và tốc độ cần được thống kê từ mạng đã dựng với đúng số biến của từng lần chạy. Chương này không gán sẵn các con số từ một cấu hình khác, vì việc bổ sung tầng cao hoặc thay đổi độ rộng mạng làm thay đổi chi phí.
