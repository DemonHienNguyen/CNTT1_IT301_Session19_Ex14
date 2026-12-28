# Phân tích và thiết kế: tải trọng xe nhỏ nhất

## 1. Input / Output

### `trips_needed(weights, capacity)`

Số chuyến khi xếp các kiện theo đúng thứ tự trong `weights`, mỗi chuyến tính tổng khối lượng không vượt `capacity`.

| Trường hợp | Đầu vào | Trả về |
|---|---|---|
| Danh sách rỗng | `weights=[]`, `capacity` bất kỳ | `0` |
| Một hoặc nhiều kiện | `weights` là list số; `capacity >= max(weights)` | Số chuyến nguyên |
| Capacity nhỏ hơn kiện nặng nhất | Ví dụ `[30]`, `capacity=20` | Hàm không có cơ chế thông báo riêng; đoạn mô phỏng có thể tạo chuyến với kiện lớn hơn capacity, nên `trips_needed` chỉ được gọi với `capacity >= max(weights)` trong bài toán `min_capacity` |

Hàm giả định mọi kiện không nặng hơn `capacity`. Nếu vi phạm giả định thì kết quả không được dùng để suy ra câu trả lời hợp lệ.

Ví dụ:

- `trips_needed([12, 7, 30, 8, 15, 22, 5, 9], 49) = 3`;
- `trips_needed([12, 7, 30, 8, 15, 22, 5, 9], 48) = 4`.

### `min_capacity(weights, max_trips)`

| Trường hợp | Đầu vào | Trả về |
|---|---|---|
| Hợp lệ | `weights` không rỗng, các kiện dương, `max_trips > 0` | Tuple `(tải_trọng_nhỏ_nhất, số_lần_gọi_trips_needed)` |
| Danh sách rỗng | `weights=[]` | `"Không có kiện"` |
| Số chuyến không dương | `max_trips=0` hoặc âm | `"Số chuyến không hợp lệ: <max_trips>"` |
| Có kiện không dương | Có `w <= 0` | `"Khối lượng không hợp lệ: <w>"` |

Thứ tự kiểm tra bắt buộc:

1. list rỗng;
2. `max_trips <= 0`;
3. kiện không dương.

Ví dụ `min_capacity([12, 7, 30, 8, 15, 22, 5, 9], 3)` trả `(49, 7)`.

### `plan(weights, capacity)`

| Trường hợp | Đầu vào | Trả về |
|---|---|---|
| Hợp lệ | `weights` không rỗng, capacity đủ chứa mỗi kiện | List các chuyến, mỗi chuyến là list khối lượng |
| Rỗng | `weights=[]` | `[]` |

`plan` không đảo thứ tự kiện. Ví dụ `plan(W, 49)` trả:

```text
[[12, 7, 30], [8, 15, 22], [5, 9]]
```

Hàm này giả định `capacity` đủ chứa kiện nặng nhất và chỉ được dùng để tạo kế hoạch theo thứ tự xếp.

## 2. Vì sao tìm nhị phân được

Khi tải trọng `c` tăng:

- Một kiện vẫn thuộc cùng chuyến hoặc có thể cùng chuyến với nhiều kiện hơn;
- kiện không bắt buộc chuyển sang chuyến mới sớm hơn;
- tổng số chuyến không thể tăng.

Do đó `trips_needed(weights, c)` là hàm không tăng theo `c`.

Điều kiện cần:

```text
trips_needed(weights, c) <= max_trips
```

cũng không khó xảy ra hơn khi `c` tăng. Trên đoạn tải trọng `[max(weights), sum(weights)]`, kết quả các capacity có dạng:

```text
Sai, Sai, ..., Sai, Đúng, Đúng, ..., Đúng
```

Vì vậy cần tìm vị trí `c` đầu tiên thỏa điều kiện. Đây là tìm “vị trí chèn/lần chuyển sai sang đúng”, nên có thể dùng tìm nhị phân thay vì thử từng capacity.

Biên:

- `lo = max(weights)` vì capacity nhỏ hơn kiện nặng nhất không thể chở hết.
- `hi = sum(weights)` vì một chuyến duy nhất chứa mọi kiện.

### Bảng mô phỏng cho kịch bản

`W = [12, 7, 30, 8, 15, 22, 5, 9]`.

| Tải trọng c | Chia chuyến theo thứ tự | `trips_needed(W, c)` |
|---|---|---|
| 30 | `[12,7]`, `[30]`, `[8,15]`, `[22,5]`, `[9]` | 5 |
| 40 | `[12,7]`, `[30,8]`, `[15,22]`, `[5,9]` | 4 |
| 48 | `[12,7]`, `[30,8]`, `[15,22,5]`, `[9]` | 4 |
| 49 | `[12,7,30]`, `[8,15,22]`, `[5,9]` | 3 |
| 60 | Có thể gom trong 3 chuyến | 3 |
| 108 | Một chuyến chứa tổng 108 | 1 |

Chia chuyến chính xác cho `c=30`:

- `12 + 7 = 19`, thêm 30 vượt → chuyến `[12,7]`;
- `[30]`;
- `8 + 15 = 23`, thêm 22 vượt → `[8,15]`;
- `22`, thêm 5 không vượt (`22+5=27`) → chuyến `[22,5]`;
- thêm 9 thì `27+9>30`, vì vậy 9 sang chuyến cuối `[9]`.

Tổng là 5 chuyến: `[12,7]`, `[30]`, `[8,15]`, `[22,5]`, `[9]`.

Với `c=40`:

- `[12,7]`, thêm 30 thì 49 >40 → chuyến 1;
- `[30,8] =38`, thêm 15 vượt;
- `[15,22]=37`, thêm 5 vượt;
- `[5,9]=14`.

Tổng là 4 chuyến.

## 3. Giải thuật `min_capacity`, câu bất biến và lưu đồ

### B1. Kiểm tra dữ liệu

- Nếu `weights` rỗng, trả `"Không có kiện"`.
- Nếu `max_trips <= 0`, trả `"Số chuyến không hợp lệ: <max_trips>"`.
- Nếu gặp kiện `w <= 0`, trả `"Khối lượng không hợp lệ: <w>"`.

### B2. Khởi tạo đoạn tìm

```text
lo = max(weights)
hi = sum(weights)
ans = hi
checks = 0
```

### B3. Tính giữa đoạn

```text
mid = (lo + hi) // 2
checks += 1
```

### B4. Mô phỏng

Gọi `trips_needed(weights, mid)`:

- Nếu số chuyến <= `max_trips`, `mid` có thể là đáp án:
  - ghi `ans = mid`;
  - tìm bên trái: `hi = mid - 1`.
- Ngược lại `mid` quá nhỏ:
  - tìm bên phải: `lo = mid + 1`.

### B5. Kết thúc

Khi `lo > hi`, trả `(ans, checks)`.

**Câu bất biến:**

- Đoạn `[lo, hi]` còn chứa tải trọng nhỏ nhất cần tìm nếu đáp án tồn tại.
- `ans` là capacity đã thỏa `trips_needed <= max_trips` và bé nhất được ghi nhận trong quá trình tìm.
- Không có capacity thỏa điều kiện được bỏ sót ở bên trái đoạn còn tìm.

Lưu đồ:

```text
Bắt đầu
  |
  v
weights rỗng? --Có--> Không có kiện
  |Không
  v
max_trips <= 0? --Có--> Số chuyến không hợp lệ
  |Không
  v
Có kiện <= 0? --Có--> Khối lượng không hợp lệ
  |Không
  v
lo=max(weights), hi=sum(weights), ans=hi
  |
  v
lo <= hi? --Không--> Trả (ans, checks)
  |Có
  v
mid=(lo+hi)//2, checks++
  |
  v
trips_needed(mid)<=max_trips?
  |Có                         |Không
  v                            v
ans=mid, hi=mid-1           lo=mid+1
  |                            |
  +------------ quay lại --------+
```

## 4. Chạy tay `max_trips = 3`

`W = [12, 7, 30, 8, 15, 22, 5, 9]`.

- `lo = max(W) = 30`;
- `hi = sum(W) = 108`;
- `ans = 108`.

| Vòng | lo | hi | mid | Số chuyến | Quyết định |
|---|---:|---:|---:|---:|---|
| 1 | 30 | 108 | 69 | 2 | Đúng; ghi 69, `hi=68` |
| 2 | 30 | 68 | 49 | 3 | Đúng; ghi 49, `hi=48` |
| 3 | 30 | 48 | 39 | 4 | Sai; `lo=40` |
| 4 | 40 | 48 | 44 | 4 | Sai; `lo=45` |
| 5 | 45 | 48 | 46 | 4 | Sai; `lo=47` |
| 6 | 47 | 48 | 47 | 4 | Sai; `lo=48` |
| 7 | 48 | 48 | 48 | 4 | Sai; `lo=49` |

Sau vòng 7: `lo=49 > hi=48`, dừng, `ans=49`. Đây là 7 lần gọi `trips_needed`.

Số chuyến ở một số capacity cần đối chiếu lại bằng mô phỏng; ví dụ `capacity=69` chắc chắn đủ 2 chuyến, `capacity=49` là 3 chuyến, `capacity=48` là 4 chuyến.

## 5. Bộ dữ liệu thử

Kết quả mong đợi được tính tay trước; kết quả chạy thật lấy từ kịch bản và pytest.

| Đầu vào | Bẫy | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| `min_capacity(W, 3)` | Tìm capacity nhỏ nhất | `(49, 7)` | `(49, 7)` |
| `min_capacity(W, 1)` | Chỉ cho phép 1 chuyến | `(108, 7)` | `(108, 7)` |
| `min_capacity(W, 8)` | Số chuyến >= số kiện | `(30, 6)` | `(30, 6)` |
| `min_capacity(W, 10)` | max_trips không cần vượt số kiện | `(30, 6)` | `(30, 6)` |
| `plan(W, 49)` | Kế hoạch theo thứ tự | `[[12,7,30],[8,15,22],[5,9]]` | Trùng |
| `len(plan(W,48))` | Capacity nhỏ hơn đáp án | `4` | `4` |
| `min_capacity([],3)` | List rỗng | `"Không có kiện"` | `"Không có kiện"` |
| `min_capacity(W,0)` | Số chuyến không dương | `"Số chuyến không hợp lệ: 0"` | `"Số chuyến không hợp lệ: 0"` |
| `min_capacity([5,0,7],2)` | Khối lượng không dương | `"Khối lượng không hợp lệ: 0"` | `"Khối lượng không hợp lệ: 0"` |
| `min_capacity([5,-2],2)` | Khối lượng âm | `"Khối lượng không hợp lệ: -2"` | `"Khối lượng không hợp lệ: -2"` |

Kịch bản chạy thử:

```text
3 chuyến -> (49, 7)
1 chuyến -> (108, 7)
8 chuyến -> (30, 6)
10 chuyến -> (30, 6)
Kế hoạch: [[12, 7, 30], [8, 15, 22], [5, 9]]
Không có kiện | Số chuyến không hợp lệ: 0 | Khối lượng không hợp lệ: 0
```

## 6. Độ phức tạp

Gọi:

- `n` = số kiện;
- `S` = tổng khối lượng.

### `trips_needed`

Duyệt tối đa `n` kiện:

```text
O(n)
```

Không phụ thuộc vào `S` trong hằng số vòng lặp.

### `plan`

Duyệt tối đa `n` kiện và tạo các list chuyến:

```text
O(n)
```

Tổng bộ nhớ có thể `O(n)` do lưu kế hoạch.

### `min_capacity`

Đoạn `[max(weights), sum(weights)]` có độ rộng gần `S`. Tìm nhị phân cần:

```text
O(log(S - max(weights)))
```

lần gọi `trips_needed`. Mỗi lần mô phỏng mất `O(n)`:

```text
O(n log S)
```

Số lần gọi không quá khoảng bit của độ rộng đoạn cộng 1. Test yêu cầu kiểm tra tối đa `S.bit_length() + 1`.

### So với thử từng tải trọng

Nếu thử lần lượt từ `max(weights)` tới đáp án `C`:

```text
O((C - max(weights)) * n)
```

trường hợp xấu có thể rất lớn khi `C` hoặc `S` tới hàng chục triệu.

Tìm nhị phân tốt hơn theo chiều tải trọng: thay độ dài tuyến tính `S` bằng `log S`, vì `S` cần đến hàng chục triệu thì `log S` chỉ khoảng vài chục.

## 7. Kiểm tra thực tế

Kết quả chạy:

```text
python tai_trong_xe.py
```

khớp kịch bản.

Kết quả test:

```text
python -m pytest -q
.....                                                    [100%]
5 passed in 0.31s
```
