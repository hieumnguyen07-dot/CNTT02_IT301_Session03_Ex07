# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
| --- | --- | --- |
| 1 | 10600000 | principal (10000000) |
| 2 | 11200000 | principal (10000000) |
| 3 | 11800000 | principal (10000000) |

* **Lãi mỗi năm đang được tính trên số tiền nào?** Lãi mỗi năm đang bị tính cố định trên vốn gốc ban đầu (principal = 10000000), tức là công thức đang tính lãi đơn thay vì tính trên số dư cuối năm trước (lãi kép).
* **Vì sao năm 1 vẫn đúng?** Ở năm đầu tiên (years = 1), số dư đầu năm chính bằng vốn gốc ban đầu (principal), nên phép tính principal + principal \* rate // 100 tình cờ khớp với công thức lãi kép.

## 2. Phần ghép đúng

Gọi prev = balance_after(principal, rate, years - 1) là số dư đầu năm hiện tại (cũng là số dư cuối năm trước). Lãi năm hiện tại phải tính trên prev:

```
prev = balance_after(principal, rate, years - 1)
return prev + prev * rate // 100
```

**Kiểm tra lại với 3 năm (principal = 10000000, rate = 6):**

* Năm 0: 10000000
* Năm 1: 10000000 + 10000000 \* 6 // 100 = 10600000
* Năm 2: 10600000 + 10600000 \* 6 // 100 = 10600000 + 636000 = 11236000
* Năm 3: 11236000 + 11236000 \* 6 // 100 = 11236000 + 674160 = 11910160 (khớp với ngân hàng).

## 3. years = 0 và cơ sở đúng

* **Với years = 0, lời gọi tiếp theo của mã hiện tại là gì?** Vì điều kiện dừng hiện tại là if years == 1:, khi truyền years = 0, hàm bỏ qua điều kiện này và gọi đệ quy balance_after(10000000, 6, -1), sau đó gọi tiếp -2, -3... tiến mãi về âm vô cực cho tới khi tràn ngăn xếp và văng lỗi RecursionError.

* **Sửa trường hợp cơ sở thế nào?** Đổi điểm dừng về đầu vào hợp lệ nhỏ nhất là years == 0 và trả về vốn gốc ban đầu:

  if years == 0: return principal

## 4. Chạy tay history(10000000, 6, 2)

1. history(10000000, 6, 2) gọi history(10000000, 6, 1).append(balance_after(10000000, 6, 2)).
2. history(10000000, 6, 1) gọi history(10000000, 6, 0).append(balance_after(10000000, 6, 1)).
3. **Tầng years = 0:** history(10000000, 6, 0) chạm điều kiện cơ sở và trả về list \[10000000\].
4. **Tầng years = 1 trả về None:** Tầng này thực hiện \[10000000\].append(10600000). Phương thức .append() sửa list tại chỗ nhưng giá trị trả về của chính nó là None, do đó tầng years = 1 trả về None cho tầng trên.
5. **Tầng years = 2 gây AttributeError:** Tầng này nhận None từ tầng years = 1 và cố gọi None.append(11236000), làm chương trình dừng đột ngột với lỗi AttributeError: 'NoneType' object has no attribute 'append'.

## 5. history sau khi sửa; số lời gọi

* **Cách sửa trả về list đúng:** Tách bước cập nhật list ra khỏi câu lệnh return:

  def history(principal, rate, years): if years == 0: return \[principal\] prev_history = history(principal, rate, years - 1) prev_balance = prev_history\[-1\] prev_history.append(prev_balance + prev_balance \* rate // 100) return prev_history

* **Đánh giá số lời gọi hàm:**

  * Nếu giữ cách gọi lại balance_after(principal, rate, years) ở mỗi tầng của history, thì với years = n: history tự gọi chính nó n + 1 lần (từ n về 0), đồng thời ở n tầng (từ n về 1) lại gọi balance_after(k) tốn thêm k + 1 lần gọi mỗi tầng. Tổng số lời gọi sẽ lên tới: (n + 1) + tổng(k + 1) với k chạy từ 1 đến n, bằng (n^2 + 5n + 2) / 2 (độ phức tạp O(n^2)).
  * **Cách tối ưu chỉ cần n lần gọi đệ quy (tổng n + 1 khung ngăn xếp, độ phức tạp O(n)):** Phần tử cuối cùng của prev_history (prev_history\[-1\]) chính là số dư của năm years - 1. Ta chỉ cần lấy prev_history\[-1\] để tính lãi cho năm hiện tại rồi nối vào cuối list mà không cần gọi balance_after thêm lần nào.

## 6. Làm tròn từng năm và làm tròn ở cuối

* **Vì sao phải làm tròn xuống từng năm thay vì tính một lần ở cuối?** Theo nghiệp vụ ngân hàng, tiền lãi được kết toán và hạch toán vào sổ tiết kiệm của khách hàng sau mỗi chu kỳ 1 năm. Vì hệ thống tiền tệ sử dụng đơn vị đồng (số nguyên), phần lẻ thập phân phát sinh trong năm đó bị cắt bỏ ngay tại thời điểm tất toán năm và không được giữ lại để sinh lãi kép ở các năm tiếp theo. Nếu tính gộp một lần ở cuối bằng công thức lũy thừa, phần lẻ của năm trước vẫn vô tình tham gia nhân lãi cho năm sau, gây lệch số dư thực tế của ngân hàng.

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
| --- | --- | --- | --- | --- |
| 999 | 7% | 2 | 1142 | 1143 |

Giải thích ví dụ trong bảng: Làm tròn từng năm cho năm 1 là 999 + 999 \* 7 // 100 = 999 + 69 = 1068; năm 2 là 1068 + 1068 \* 7 // 100 = 1068 + 74 = 1142. Nếu tính gộp ở cuối: 999 \* 107 \* 107 // 10000 = 11437551 // 10000 = 1143 (lệch 1 đồng).
