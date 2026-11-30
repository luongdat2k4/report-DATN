# Hướng dẫn chạy script tải ERA5 trên Windows

Hướng dẫn tải dữ liệu từ **01/2018 đến 12/2024** bằng PowerShell, dùng script trong `Back_End/ai-training`.

## 1. Điều kiện trước khi chạy

- Có kết nối Internet; giữ máy bật và không để Sleep trong lúc tải.
- Đã tạo tài khoản Copernicus CDS và chấp nhận điều khoản của cả hai dataset:
  - [ERA5 hourly data on single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download).
  - [ERA5 hourly data on pressure levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels?tab=download).
- Có file `%USERPROFILE%\.cdsapirc`, thường là `C:\Users\ADMIN\.cdsapirc`, với nội dung:

```yaml
url: https://cds.climate.copernicus.eu/api
key: TOKEN_CA_NHAN_CUA_BAN
```

Không đưa token thật vào tài liệu hoặc Git. Xem [hướng dẫn API chính thức](https://cds.climate.copernicus.eu/how-to-api).

Môi trường `.venv` và các thư viện tải dữ liệu đã được chuẩn bị trong dự án ở phiên làm việc này. Các lệnh bên dưới dùng trực tiếp Python trong `.venv`, không cần kích hoạt môi trường.

## 2. Xem tiến độ của bộ tải đang chạy nền

Nếu bộ tải đã chạy nền, chỉ cần mở PowerShell và chạy:

```powershell
Get-Content E:\DoAn\Back_End\ai-training\data\era5_raw\sequential.stdout.log -Tail 15 -Wait
```

Lệnh này hiển thị 15 dòng cuối và chờ nhật ký mới. Nhấn **Ctrl+C** chỉ dừng xem log, không dừng bộ tải nền.

Để xem nhật ký lỗi và thanh tiến độ truyền file:

```powershell
Get-Content E:\DoAn\Back_End\ai-training\data\era5_raw\sequential.stderr.log -Tail 15 -Wait
```

File `stderr.log` có thể chứa thông báo INFO và thanh tiến độ bình thường, không chỉ lỗi.

Các file `sequential.stdout.log` và `sequential.stderr.log` do cách chạy nền hiện tại tạo ra. Nếu chạy trực tiếp theo mục 3, nhật ký được hiển thị trong terminal và không tự ghi vào hai file này.

## 3. Chạy bộ tải trực tiếp trong terminal

**Chỉ khởi chạy khi bộ tải cũ đã dừng.** Bộ tải mới có khóa kho để ngăn hai tiến trình ghi cùng thư mục dữ liệu.

Mở PowerShell và vào đúng thư mục:

```powershell
cd E:\DoAn\Back_End\ai-training
```

Chạy:

```powershell
$env:PYTHONIOENCODING = 'utf-8'

.\.venv\Scripts\python.exe -u -m training.data.download_era5 --years 2018-2024 --pressure-levels 850,500 --static --out-dir data/era5_raw --max-pending 1
```

Ý nghĩa các tham số:

| Tham số | Ý nghĩa |
| --- | --- |
| `--years 2018-2024` | Tải đủ 7 năm; mặc định lấy cả 12 tháng mỗi năm. |
| `--pressure-levels 850,500` | Lấy thêm dữ liệu tại hai tầng 850 và 500 hPa. |
| `--static` | Lấy địa hình và mặt nạ đất/biển. |
| `--out-dir data/era5_raw` | Nơi lưu dữ liệu, tính từ thư mục `ai-training`. |
| `--max-pending 1` | Chỉ giữ một yêu cầu chưa tải xong; tải xong mới gửi yêu cầu tiếp theo. |

Khi chạy trực tiếp, giữ cửa sổ terminal mở. Nhấn **Ctrl+C** để dừng bộ tải. Đóng terminal có thể dừng tiến trình.

Nếu báo kho đang được bộ tải khác giữ khóa, không chạy thêm và không xóa file khóa; hãy xem log của tiến trình đang chạy.

## 4. Dữ liệu được lưu ở đâu?

```text
E:\DoAn\Back_End\ai-training\data\era5_raw\
├── single\
│   ├── era5_sl_2018-01.nc
│   ├── era5_sl_2018-02.nc
│   └── ... đến era5_sl_2024-12.nc
├── pressure\
│   ├── era5_pl_2018-01.nc
│   ├── era5_pl_2018-02.nc
│   └── ... đến era5_pl_2024-12.nc
├── static\
│   └── era5_static.nc
├── requests.json
└── requests.lock
```

- `single`: nhiệt độ, điểm sương, gió U/V, khí áp mực biển, mưa và mây theo giờ.
- `pressure`: địa thế vị, nhiệt độ, gió U/V và độ ẩm riêng tại hai tầng, ở các mốc 00/06/12/18 UTC.
- `static`: địa hình và mặt nạ đất/biển dùng chung.
- `requests.json`: lưu mã CDS, nội dung và trạng thái yêu cầu để tiếp tục sau khi khởi động lại; không chứa API key.
- `requests.lock`: khóa do hệ điều hành quản lý; tự nhả khi tiến trình kết thúc.

Mỗi file tháng là NetCDF `.nc`. File đang tải có đuôi `.nc.part`; file chỉ chuyển thành `.nc` sau khi tải và xử lý hoàn tất. CDS có thể trả ZIP, script sẽ giải nén và gộp thành NetCDF.

Đủ giai đoạn có **84 file bề mặt + 84 file tầng cao + 1 file tĩnh = 169 file dữ liệu**. Những file này nằm trên ổ đĩa, không tự ghi vào MongoDB.

## 5. Hiểu trạng thái và biết khi nào tải xong

| Trạng thái/thông báo | Ý nghĩa |
| --- | --- |
| `accepted` | CDS đã nhận yêu cầu, đang xếp hàng; chưa có dữ liệu để tải. |
| `running` | CDS đang xử lý yêu cầu. |
| `successful` | CDS đã xử lý xong; script có thể tải kết quả về máy. |
| `Đang tải ...` | Script đang lấy file từ kết quả CDS đã lưu. |
| `Xong ...` | File đã tải và xử lý xong trên máy. |
| `Tiến độ 169/169 file` | Đã có đủ các file trong mục tiêu tải. |
| `Hoàn tất. Bước tiếp: ...` | Bộ tải đã hoàn thành. |

`successful` của một yêu cầu không có nghĩa là toàn bộ 7 năm đã tải xong. Bộ tải kiểm tra hàng đợi mặc định mỗi 60 giây.

Kiểm tra số file đã hoàn tất bằng PowerShell:

```powershell
(Get-ChildItem E:\DoAn\Back_End\ai-training\data\era5_raw\single -Filter 'era5_sl_*.nc').Count

(Get-ChildItem E:\DoAn\Back_End\ai-training\data\era5_raw\pressure -Filter 'era5_pl_*.nc').Count

Test-Path E:\DoAn\Back_End\ai-training\data\era5_raw\static\era5_static.nc
```

Nếu thư mục chỉ chứa giai đoạn 2018–2024, kết quả mong đợi là `84`, `84`, `True`. Đây là kiểm tra số lượng, chưa xác minh toàn bộ nội dung từng file.

Có thể xem yêu cầu của tài khoản tại [CDS Your requests](https://cds.climate.copernicus.eu/requests).

## 6. Tiếp tục sau khi mất mạng hoặc khởi động lại máy

Khi chắc chắn tiến trình cũ đã dừng, chạy lại **cùng lệnh ở mục 3**, giữ nguyên thư mục dữ liệu và `requests.json`.

- File `.nc` đã hoàn tất được bỏ qua.
- Yêu cầu đã có mã CDS được kiểm tra và lấy tiếp, không tự gửi trùng.
- Lỗi kiểm tra/tải được thử lại theo `--retries`, mặc định 3 lần; hết lượt thì script dừng.
- File đang tải dở có thể phải tải lại từ đầu; không bảo đảm tiếp tục từ đúng số byte đã tải.
- Sau khi máy khởi động lại, cần tự chạy lại lệnh; script chưa được cấu hình tự khởi động cùng Windows.

Nếu mất phản hồi đúng lúc gửi một yêu cầu mới, script giữ trạng thái `submitting` và dừng để tránh gửi trùng. Kiểm tra request trên CDS rồi tiếp nhận mã đúng tháng, vùng và biến dữ liệu bằng tham số bổ sung:

```powershell
--adopt-request single/era5_sl_2018-02.nc=REQUEST_ID_THUC_TE
```

Đây là tham số thêm vào lệnh đầy đủ ở mục 3; không chạy riêng dòng này và không dùng mã ví dụ thay cho mã thực tế. Không xóa cả `requests.json` khi còn yêu cầu đang chờ.

## 7. Khi CDS từ chối yêu cầu

- **`required licences not accepted`**: vào trang Download của cả hai dataset để chấp nhận điều khoản bằng đúng tài khoản đã tạo API key.
- **`Maximum number queued requests ... request data sequentially`**: CDS yêu cầu gửi tuần tự. Giữ `--max-pending 1`. Bộ tải tự lưu lịch sử mã bị từ chối do hạn mức, chờ yêu cầu đang có tải xong rồi gửi lại phần bị từ chối.
- **`accepted` lâu**: đang chờ phía CDS, không phải bằng chứng script bị treo. Kiểm tra nhật ký và Your requests trước khi khởi động lại.
- Với lý do từ chối khác hoặc request hết hạn: kiểm tra chi tiết trên CDS trước khi sửa manifest hay gửi lại.

## 8. Mã nguồn liên quan

- [Script tải ERA5](../Back_End/ai-training/training/data/download_era5.py).
- [Hàng đợi và lưu mã yêu cầu](../Back_End/ai-training/training/data/era5_queue.py).
- [Kiểm thử phục hồi hàng đợi](../Back_End/ai-training/tests/test_download_queue.py).
- [README huấn luyện](../Back_End/ai-training/README.md).

Tải xong không tự chạy tiền xử lý hoặc huấn luyện. Hai bước đó được thực hiện bằng các lệnh riêng.
