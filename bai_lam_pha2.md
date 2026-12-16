# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Nguyễn Thiên Phú
- **Lớp:** HCM-KS25-CNTT6
- **Link repository:** https://github.com/HCM-KS25-CNTT6-IT301/HCM-KS25-CNTT6_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/share/34d6d0bd-94fd-428f-9e35-3fafe87593f9

## 4.6. Hội viên rời hàng chờ

> Chấm trực tiếp trên file fitzone/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest
TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
> Hai hàm test chấm trực tiếp trên file fitzone/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 hội viên, hội viên đó rời hàng | Đúng| |
| TH3. Hội viên cuối rời hàng, sau đó thêm 1 hội viên mới | Đúng| |
| TH4. Mã hội viên không có trong hàng | Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n)|	Xấu nhất phải duyệt từ head đến hết hàng (value ở cuối hàng hoặc không có) nên mất n bước. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) |Xấu nhất phải duyệt từ head đến hết hàng (value ở cuối hàng hoặc không có) nên mất n bước.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

(Viết 1-2 câu – xoá dòng này)
Không giảm, roi_hang vẫn là O(n). Danh sách liên kết đôi chỉ giúp gỡ node trong O(1) mà không cần giữ node đứng trước (đã là O(1) rồi), còn bước tìm node theo value vẫn phải duyệt từ đầu hàng nên bước này vẫn chiếm O(n).