# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Chọn menu** | Lựa chọn 1–5 (str) | Thực hiện chức năng tương ứng hoặc thoát | Lựa chọn không hợp lệ. / Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
| **1. Phương án ít tờ nhất** | Số tiền (str -> int, bội 10.000đ, 10.000đ–3.000.000đ) | Đổi: <số tờ> tờ <mệnh giá>, ...<br>Đã đổi: <số tiền> | Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ |
| **2. Số cách đổi** | Số tiền (str -> int, bội 10.000đ, 10.000đ–3.000.000đ) | Có <số cách> cách đổi <số tiền>. | Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ |
| **3. Lịch sử đổi trong phiên** | Không nhập thêm | Danh sách các khoản tiền đã đổi trong phiên | Chưa có lượt đổi nào. |
| **4. Đo so sánh hai giải pháp** | Không nhập thêm | Thời gian chạy (ms) của Giải pháp 1 và 2 với 500.000đ, 1.000.000đ, 1.500.000đ | Không có |
| **5. Thoát** | Không nhập thêm | Chúc mừng năm mới! Hẹn gặp lại. | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách rỗng lưu lịch sử giao dịch trong phiên.
2. Lặp vô hạn: gọi show_menu() và đọc lựa chọn từ bàn phím:
   - **Chọn 1:** Đọc số tiền -> kiểm tra bằng parse_amount() -> gọi fewest_notes() in phương án đổi -> lưu vào lịch sử và in Đã đổi: <số tiền>. Sai định dạng/khoảng thì bắt ValueError và in Lỗi: <thông báo>.
   - **Chọn 2:** Đọc số tiền -> kiểm tra bằng parse_amount() -> gọi hàm đếm số cách đổi và in kết quả. Lỗi thì in Lỗi: <thông báo>.
   - **Chọn 3:** Nếu lịch sử rỗng in Chưa có lượt đổi nào.; ngược lại in các số tiền đã đổi.
   - **Chọn 4:** Gọi benchmark(AMOUNTS) và in thời gian đo được (ms).
   - **Chọn 5:** In Chúc mừng năm mới! Hẹn gặp lại. và thoát vòng lặp.
   - **Nhập sai:** In thông báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)

- **Cách làm:** Đệ quy chia 2 nhánh tại mệnh giá DENOMS[i]: lấy thêm 1 tờ DENOMS[i] hoặc bỏ qua mệnh giá này để xét i + 1. Cơ sở: amount == 0 trả về 1; amount < 0 hoặc hết mệnh giá trả về 0.
- **Cây lời gọi với 50.000đ** (bỏ qua 500k, 200k, 100k vì trả về 0; xét từ 50k):

(50k, 50k)
├── [lấy 50k] -> (0, 50k) => 1  (1 tờ 50k)

└── [bỏ 50k]  -> (50k, 20k)
    
    ├── [lấy 20k] -> (30k, 20k)
   
    │   ├── [lấy 20k] -> (10k, 20k)
    
    │   │   ├── [lấy 20k] -> (-10k, 20k) => 0
    
    │   │   └── [bỏ 20k]  -> (10k, 10k) -> (0, 10k) => 1  (2 tờ 20k + 1 tờ 10k)
    
    │   └── [bỏ 20k]  -> (30k, 10k) -> ... -> (0, 10k) => 1  (1 tờ 20k + 3 tờ 10k)
    
    └── [bỏ 20k]  -> (50k, 10k) -> ... -> (0, 10k) => 1  (5 tờ 10k)
Tổng cộng: 4 cách.

### Giải pháp 2

- **Cách làm:** Giữ nguyên công thức truy hồi của Giải pháp 1 nhưng dùng đệ quy có ghi nhớ (@lru_cache) để lưu kết quả từng trạng thái (amount, i) đã tính, tránh lặp lại các nhánh con trùng nhau.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm, bùng nổ nhánh theo hàm mũ với số tiền lớn | Rất nhanh, xử lý 3.000.000đ dưới 1 giây (vài ms) |
| Bộ nhớ phụ | Thấp, chỉ tốn ngăn xếp đệ quy O(N) | Cao hơn, tốn bảng cache lưu tối đa N x 6 trạng thái |
| Độ sâu đệ quy | Tối đa (amount / 10000) + 6 (tối đa 306 tầng) | Tối đa (amount / 10000) + 6 (tối đa 306 tầng) |
| Độ dễ đọc | Cao, bám sát định nghĩa đệ quy gốc | Cao, chỉ thêm decorator lưu cache |
| Phù hợp quầy đổi tiền | Không phù hợp với khoản tiền lớn vì gây chậm | Rất phù hợp, phản hồi tức thì mọi mức tiền |

Phiên bản Python, máy đo: (Điền phiên bản Python trên máy của bạn, ví dụ: Python 3.12, Windows 11)

| Số tiền | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500.000đ | (điền số đo) | (điền số đo) |
| 1.000.000đ | (điền số đo) | (điền số đo) |
| 1.500.000đ | (điền số đo) | (điền số đo) |

Lựa chọn và lý do: Chọn **Giải pháp 2** vì loại bỏ được việc tính trùng lặp bài toán con, đảm bảo tốc độ phản hồi nhanh cho mọi mức tiền lên tới 3.000.000đ tại quầy giao dịch.
