# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử


| Bộ | Dữ liệu (buyers, min_orders)                   | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2)      |
| --- | ------------------------------------------------ | ---------------- | --------------------- | ------------ | ----------------------------------- |
| 1   | (["KH01", "KH02", "KH01", "KH03", "KH01"], 2)    | ['KH01']         | ['KH01']              | Đúng       | ['KH01'] / ['KH01']                 |
| 2   | (["KH01", "KH02", "KH01", "KH02"], 2)            | ['KH01', 'KH02'] | []                    | Sai          | ['KH01', 'KH02'] / ['KH01', 'KH02'] |
| 3   | (["kh01", " KH01 ", "KH01", "kh02"], 2)          | ['KH01']         | []                    | Sai          | ['KH01'] / ['KH01']                 |
| 4   | (["KH09", "KH02", "KH09", "KH02", "KH09"], 2)    | ['KH02', 'KH09'] | ['KH09']              | Sai          | ['KH02', 'KH09'] / ['KH02', 'KH09'] |
| 5   | ([], 2)                                          | []               | []                    | Đúng       | [] / []                             |
| 6   | ([" kh09 ", "KH02", "KH09", "kh02 ", "KH01"], 2) | ['KH02', 'KH09'] | []                    | Sai          | ['KH02', 'KH09'] / ['KH02', 'KH09'] |

## 2. Các lỗi tìm được


| Lỗi | Bộ dữ liệu làm lộ lỗi                        | Dòng lệnh gây lỗi                                | Nguyên nhân                                                                                                                              |
| ---- | -------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 1    | Bộ 2 (min_orders = 2, mỗi khách đúng 2 đơn) | if buyers.count(b) > min_orders and b not in result: | Dùng > thay vì >=, bỏ sót toàn bộ khách có đúng min_orders đơn trong khi đề yêu cầu "từ min_orders đơn trở lên".      |
| 2    | Bộ 3 (["kh01", " KH01 ", "KH01", "kh02"])         | for b in buyers: và buyers.count(b)                 | Không chuẩn hoá chuỗi (.strip().upper()) trước khi đếm nên cùng một mã khách bị tách thành các chuỗi khác nhau.         |
| 3    | Bộ 4 (["KH09", "KH02", "KH09", "KH02", "KH09"])   | return result (thiếu bước sắp xếp)              | Trả về result theo thứ tự xuất hiện lần đầu trong buyers thay vì sắp xếp tăng dần theo mã khách như docstring quy định. |

### **Chạy tay lỗi 1**

* Đầu vào: buyers = ["KH01", "KH02", "KH01", "KH02"], min\_orders = 2.
* Khởi tạo result = [].
* Lặp b = "KH01": buyers.count("KH01") = 2. Kiểm tra 2 > 2 cho kết quả False → không thêm "KH01".
* Lặp b = "KH02": buyers.count("KH02") = 2. Kiểm tra 2 > 2 cho kết quả False → không thêm "KH02".
* Lặp các phần tử còn lại tương tự đều False. Kết quả trả về [] (sai, đúng phải là ['KH01', 'KH02']).

### **Chạy tay lỗi 2**

* Đầu vào: buyers = ["kh01", " KH01 ", "KH01", "kh02"], min\_orders = 2.
* Khởi tạo result = [].
* Lặp b = "kh01": buyers.count("kh01") = 1 (vì " KH01 " và "KH01" khác chuỗi) → 1 > 2 là False.
* Lặp b = " KH01 ": buyers.count(" KH01 ") = 1 → False.
* Lặp b = "KH01": buyers.count("KH01") = 1 → False.
* Lặp b = "kh02": buyers.count("kh02") = 1 → False.
* Kết quả trả về [] (sai, đúng phải là ['KH01'] vì KH01 có 3 đơn).

### **Chạy tay lỗi 3**

* Đầu vào: buyers = ["KH09", "KH02", "KH09", "KH02", "KH09"], min\_orders = 2 (giả sử đã sửa >=).
* b = "KH09": đếm được 3 >= 2, "KH09" not in result → result = ["KH09"].
* b = "KH02": đếm được 2 >= 2, "KH02" not in result → result = ["KH09", "KH02"].
* Các phần tử sau đã có trong result nên bỏ qua.
* Hàm trả về ["KH09", "KH02"] chưa được sắp tăng dần (sai thứ tự, đúng phải là ["KH02", "KH09"]).
* Đầu vào: `buyers = ["KH01", "KH02", "KH01", "KH02"]`, `min_orders = 2`.
* Khởi tạo `result = []`.
* Lặp `b = "KH01"`: `buyers.count("KH01") = 2`. Kiểm tra `2 > 2` cho kết quả `False` →\\rightarrow**→** không thêm `"KH01"`.
* Lặp `b = "KH02"`: `buyers.count("KH02") = 2`. Kiểm tra `2 > 2` cho kết quả `False` →\\rightarrow**→** không thêm `"KH02"`.
* Lặp các phần tử còn lại tương tự đều `False`. Kết quả trả về `[]` (sai, đúng phải là `['KH01', 'KH02']`).

### **Chạy tay lỗi 2**

* Đầu vào: `buyers = ["kh01", " KH01 ", "KH01", "kh02"]`, `min_orders = 2`.
* Khởi tạo `result = []`.
* Lặp `b = "kh01"`: `buyers.count("kh01") = 1` (vì `" KH01 "` và `"KH01"` khác chuỗi) →\\rightarrow**→** `1 > 2` là `False`.
* Lặp `b = " KH01 "`: `buyers.count(" KH01 ") = 1` →\\rightarrow**→** `False`.
* Lặp `b = "KH01"`: `buyers.count("KH01") = 1` →\\rightarrow**→** `False`.
* Lặp `b = "kh02"`: `buyers.count("kh02") = 1` →\\rightarrow**→** `False`.
* Kết quả trả về `[]` (sai, đúng phải là `['KH01']` vì `KH01` có 3 đơn).

### Chạy tay lỗi 3

* Đầu vào: `buyers = ["KH09", "KH02", "KH09", "KH02", "KH09"]`, `min_orders = 2` (giả sử đã sửa `>=`).
* `b = "KH09"`: đếm được `3 >= 2`, `"KH09" not in result` →\\rightarrow**→** `result = ["KH09"]`.
* `b = "KH02"`: đếm được `2 >= 2`, `"KH02" not in result` →\\rightarrow**→** `result = ["KH09", "KH02"]`.
* Các phần tử sau đã có trong `result` nên bỏ qua.
* Hàm trả về `["KH09", "KH02"]` chưa được sắp tăng dần (sai thứ tự, đúng phải là `["KH02", "KH09"]`).

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau:

Số lần so sánh của `in result`:

Big-O thời gian: O(n²) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: 0,013 giây (Python 3.13.5, Windows 11).)

## 4. Nhật ký giữ – sửa – loại bỏ


| Phần trong mã của AI                      | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                                                                                                           |
| -------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Vòng lặp for b in buyers                   | Sửa                                    | Cần chuẩn hoá mã khách (b.strip().upper()) trước khi xử lý; ở giải pháp tối ưu vẫn duyệt 1 lượt nhưng để cộng dồn vào bảng băm (dict). |
| buyers.count(b) > min_orders                 | Sửa (hàm 1) / Loại bỏ (hàm 2)      | Sai dấu > thành >=; ngoài ra list.count() chạy O(n) mỗi lần gọi làm cả hàm thành O(n²), cần thay bằng dict/Counter ở hàm 2.                      |
| b not in result và append                   | Sửa (hàm 1) / Loại bỏ (hàm 2)      | Kiểm tra in result trên list tốn O(k) mỗi bước; khi đếm bằng dict thì mỗi mã khách là duy nhất sẵn, không cần not in result.                   |
| Giá trị trả về result                    | Sửa                                    | Phải sắp xếp tăng dần (result.sort() hoặc sorted(...)) trước khi return để đúng yêu cầu xếp theo mã.                                             |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ                               | Sai hoàn toàn cả về thời gian (thực tế là O(n²)) lẫn bộ nhớ phụ (danh sách result có thể chứa tới O(n) phần tử).                             |

## 5. Giải pháp thứ hai

Ý tưởng:

Duyệt danh sách buyers đúng 1 lượt: chuẩn hoá từng mã khách (b.strip().upper()) và dùng dict (bảng băm) để đếm số đơn của từng khách trong thời gian trung bình O(1) mỗi phần tử. Sau đó lọc các mã khách có số đơn >= min\_orders rồi sắp xếp tăng dần theo mã.

Mã giả:

HÀM loyal_customers_fast(buyers, min_orders):
         counts ← từ điển rỗng
         VỚI MỖI b TRONG buyers:
              code ← bỏ khoảng trắng hai đầu và chuyển chữ hoa(b)
              counts[code] ← counts.get(code, 0) + 1
        result ← [code VỚI MỖI (code, cnt) TRONG counts NẾU cnt >= min_orders]
        SẮP XẾP result tăng dần
        TRẢ VỀ result


| Tiêu chí                              | Mã AI đã sửa (`loyal_customers`)                                           | Giải pháp thứ hai (`loyal_customers_fast`)                                           |
| --------------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| Thời gian (Big-O)                      | O(n2)O(n^2)O(n2)                                                               | O(n+klog⁡k)O(n + k\\log k)O(n+klogk) (với k≤nk \\le nk≤n là số khách khác nhau) |
| Bộ nhớ phụ (Big-O)                   | O(n)O(n)O(n)                                                                   | O(n)O(n)O(n)                                                                            |
| Thời gian đo với 50.000 đơn        | ~112 giây (cùng bậc O(n2)O(n^2)O(n2) như bản AI gốc đo`112.2932` giây) | `0.0306` giây                                                                          |
| Dễ đọc                               | Ngắn nhưng dễ gây hiểu nhầm về hiệu năng                              | Rõ ràng, tách bạch bước đếm – lọc – sắp xếp                                |
| Phù hợp với 100 đơn / 50.000 đơn | Chấp nhận được với 100 đơn; quá chậm với 50.000 đơn               | Nhanh và ổn định cho cả 100 đơn lẫn 50.000 đơn                                |

Giải pháp chọn cho báo cáo quý và lý do:

Chọn **Giải pháp thứ hai (loyal\_customers\_fast)** vì dữ liệu báo cáo quý thường có hàng chục nghìn đến hàng trăm nghìn đơn hàng: tốc độ thực tế nhanh hơn hàng nghìn lần (0.0306 giây so với 112.2932 giây ở mốc 50.000 đơn), xử lý đúng cả 3 lỗi nghiệp vụ (ngưỡng >=, chuẩn hoá mã khách, sắp xếp tăng dần) và tránh rủi ro treo hệ thống khi lượng đơn tăng đột biến.
