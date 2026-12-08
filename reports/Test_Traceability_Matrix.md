# Test Traceability Matrix & Execution Reconciliation — HW06 (Phúc `23120328`)

Tài liệu này đối chiếu đầy đủ **100% 132 test cases đã thiết kế** (`114` AI + `18` Extend) với **128 test cases hoạt động sau Audit** (loại `4 INVALID`), các request trong Postman Collection [eshop_hw06.postman_collection.json](../postman/eshop_hw06.postman_collection.json), 3 lần chạy Data-Driven CSV (`newman -d`), ma trận chuyển trạng thái đầy đủ **25/25 ô** `5 × 5` (`FR-10`), và toàn bộ **44 assertion fail** trong [newman-report.html](newman-report.html).

---

## 1. Đối chiếu số liệu thiết kế (`132` / `128`) & Thực thi (`128/128` Active Cases)

| Chỉ số | Số lượng | Diễn giải |
| :--- | :---: | :--- |
| **Tổng test cases thiết kế ban đầu** | **132** | `114` ca AI sinh (Step 1: `38 × 3`) + `18` ca Extend (Step 3: `6 × 3`). |
| **Loại bỏ sau Step 2 Audit (`INVALID`)** | **4** | `TC_PDET_30` (SEC-04 UI), `TC_PDET_32` (sai endpoint DELETE), `TC_CHK_32` (SEC-04 UI — trong Postman giữ 1 request quan sát thô không chấm SEC-04), `TC_ORD_33` (sai route DELETE). |
| **Tổng test cases hoạt động sau Audit (Active Planned — khớp Excel)** | **128** | `36` (API 1) + `37` (API 2) + `37` (API 3) + `18` (Extend) = **128** (khớp sheet Summary trong `HW06_TestCases_Audited_23120328.xlsx`). |
| **Đã thực thi trực tiếp / gộp trong Collection chính (`newman-report.html`)** | **125** | **73** ca PASS · **52** ca FAIL (bắt `BUG-01` – `BUG-08`), chạy qua `128` collection requests (`152` HTTP execs, `129` assertions: `85` pass / `44` fail). |
| **Đã thực thi bổ sung qua 3 file CSV Data-Driven (`newman-dd-api1/2/3.html`)** | **3** *(+ 36 ca CSV trùng lặp phân vùng/ma trận)* | Xem chi tiết Mục 2 bên dưới (`7` + `6` + `25` = `38` dòng CSV; riêng API 3 chạy đủ 25/25 cặp trạng thái). |
| **Design-Only chưa thực thi** | **0** | **100% (`128/128`)** test cases hợp lệ sau Audit đều đã được thực thi trên backend local `http://localhost:3000`. |

---

## 2. Kết quả chạy thực tế 3 file CSV Data-Driven (`newman -d`)

Tất cả 3 file CSV trong [postman/data/](../postman/data) đã được thực thi trực tiếp bằng [eshop_hw06_data_driven.postman_collection.json](../postman/eshop_hw06_data_driven.postman_collection.json) trên backend local `http://localhost:3000`:

| CSV Data File | Collection Folder | Iterations | HTTP Requests | Assertions (Pass / Fail) | Báo cáo HTML |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [product_detail_ids.csv](../postman/data/product_detail_ids.csv) | `DD - API 1: product_detail_ids.csv` | 7 | 7 | **2 Pass / 5 Fail** (`BUG-01`) | [newman-dd-api1.html](newman-dd-api1.html) |
| [checkout_partitions.csv](../postman/data/checkout_partitions.csv) | `DD - API 2: checkout_partitions.csv` | 6 | 24 | **2 Pass / 4 Fail** (`BUG-04`/`BUG-05`) | [newman-dd-api2.html](newman-dd-api2.html) |
| [order_status_transitions.csv](../postman/data/order_status_transitions.csv) | `DD - API 3: order_status_transitions.csv` *(đủ 25/25 ma trận)* | 25 | 210 | **73 Pass / 2 Fail** (cả 2 assertion fail thuộc `TC_ORD_M24`, `BUG-08`) | [newman-dd-api3.html](newman-dd-api3.html) |

---

## 3. Ma trận chuyển trạng thái đầy đủ `5 × 5` (`FR-10` — API 3: 25/25 ô đã thực thi)

Bộ CSV thực thi đủ 25 cặp trạng thái. Mỗi dòng kiểm tra ba điều kiện: trạng thái đã lưu trước khi chuyển, mã HTTP của lệnh chuyển và trạng thái đã lưu sau khi chuyển. Collection đọc lại đúng đơn theo ID qua `GET /api/admin/orders` trước và sau lệnh chuyển. Một chuyển hợp lệ phải lưu trạng thái đích. Một chuyển bị từ chối phải giữ nguyên trạng thái đầu. Kết quả gồm **24 ca pass và 1 ca fail**, với **73/75 assertion pass**. [Báo cáo Newman API 3](newman-dd-api3.html)

| Start Status | Target Status | Expected (`FR-10`) | Mapped TC / CSV | Executed Result |
| :--- | :--- | :--- | :--- | :--- |
| `pending` | `pending` | Reject (`400`) | `TC_ORD_14` + CSV `TC_ORD_M01` | PASS (`400` in Main & CSV) |
| `pending` | `confirmed` | Allow (`200`) | `TC_ORD_01` + CSV `TC_ORD_M02` | PASS (`200` in Main & CSV) |
| `pending` | `shipping` | Reject (`400`, skip) | `TC_ORD_06` + CSV `TC_ORD_M03` | PASS (`400` in Main & CSV) |
| `pending` | `delivered` | Reject (`400`, skip) | `TC_ORD_07` + CSV `TC_ORD_M04` | PASS (`400` in Main & CSV) |
| `pending` | `canceled` | Allow (`200`) | `TC_ORD_04` + CSV `TC_ORD_M05` | PASS (`200` in Main & CSV) |
| `confirmed` | `pending` | Reject (`400`, backward) | `TC_ORD_15` + CSV `TC_ORD_M06` | PASS (`400` in Main & CSV) |
| `confirmed` | `confirmed` | Reject (`400`, self) | CSV `TC_ORD_M07` | PASS (`400` in CSV `-d`) |
| `confirmed` | `shipping` | Allow (`200`) | `TC_ORD_02` + CSV `TC_ORD_M08` | PASS (`200` in Main & CSV) |
| `confirmed` | `delivered` | Reject (`400`, skip) | `TC_ORD_08` + CSV `TC_ORD_M09` | PASS (`400` in Main & CSV) |
| `confirmed` | `canceled` | Allow (`200`) | `TC_ORD_05` + CSV `TC_ORD_M10` | PASS (`200` in Main & CSV) |
| `shipping` | `pending` | Reject (`400`, backward) | CSV `TC_ORD_M11` | PASS (`400` in CSV `-d`) |
| `shipping` | `confirmed` | Reject (`400`, backward) | `TC_ORD_09` (CSV `TC_ORD_M12`) | PASS (`400` in CSV `-d`) |
| `shipping` | `shipping` | Reject (`400`, self) | CSV `TC_ORD_M13` | PASS (`400` in CSV `-d`) |
| `shipping` | `delivered` | Allow (`200`) | `TC_ORD_03` + CSV `TC_ORD_M14` | PASS (`200` in Main & CSV) |
| `shipping` | `canceled` | Spec Ambiguity (Admin `400`) / Reject User (`FR-10`) | `TC_ORD_EXT_02` + CSV `TC_ORD_M15` (Admin) · `TC_ORD_EXT_01` (User) | Admin: PASS (`400` in Main & CSV) · User: FAIL (`BUG-07`) |
| `delivered` | `pending` | Reject (`400`, final state) | CSV `TC_ORD_M16` | PASS (`400` in CSV `-d`) |
| `delivered` | `confirmed` | Reject (`400`, final state) | CSV `TC_ORD_M17` | PASS (`400` in CSV `-d`) |
| `delivered` | `shipping` | Reject (`400`, final state) | `TC_ORD_10` + CSV `TC_ORD_M18` | PASS (`400` in Main & CSV) |
| `delivered` | `delivered` | Reject (`400`, final state) | CSV `TC_ORD_M19` | PASS (`400` in CSV `-d`) |
| `delivered` | `canceled` | Reject (`400`, final state) | `TC_ORD_11 & EXT_03` + CSV `TC_ORD_M20` | PASS (`400` in Main & CSV) |
| `canceled` | `pending` | Reject (`400`, final state) | CSV `TC_ORD_M21` | PASS (`400` in CSV `-d`) |
| `canceled` | `confirmed` | Reject (`400`, final state) | `TC_ORD_12` + CSV `TC_ORD_M22` | PASS (`400` in Main & CSV) |
| `canceled` | `shipping` | Reject (`400`, final state) | CSV `TC_ORD_M23` | PASS (`400` in CSV `-d`) |
| `canceled` | `delivered` | Reject (`400`, final state) | `TC_ORD_13` + CSV `TC_ORD_M24` | FAIL (`200` in Main & CSV. CSV confirms stored status `delivered` instead of `canceled`, `BUG-08`) |
| `canceled` | `canceled` | Reject (`400`, final state) | CSV `TC_ORD_M25` | PASS (`400` in CSV `-d`) |

---

## 4. Bảng đối chiếu chi tiết 44 Assertion Fail trong `newman-report.html`

| # | Assertion Failed trong Newman HTML | Bug ID | Đối chiếu Spec / Giả định |
| :---: | :--- | :---: | :--- |
| 1 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_04 - Boundary ID max+1 returns 404` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 2 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_05 & 38 - Non-existent ID 999999 returns 404 JSON error` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 3 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_06 - Boundary ID = 0` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 4 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_07 - Negative boundary ID = -1` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 5 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_08 - Decimal ID = 1.5` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 6 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_09 - Non-numeric ID = abc` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 7 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_10 - Boolean literal ID = true` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 8 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_12 - URL-encoded space (%20) as ID` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 9 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_13 - URL-encoded single quote (%27) as ID (SEC-05)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 10 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_14 - Very large integer ID (99999999999999)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 11 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_15 - Beyond MAX_SAFE_INTEGER (9007199254740993)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 12 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_25 - Security SQLi boolean (1 OR 1=1) in :id (SEC-05)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 13 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_26 - Security SQLi quoted boolean (1' OR '1'='1) in :id (SEC-05)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 14 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_27 - Security SQLi stacked DROP TABLE in :id (SEC-05)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 15 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_29 - Security Path Traversal (../../api/admin/users)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 16 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_17 - Special characters @#$ in ID` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 17 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_18 - Literal string null as ID` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 18 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_19 - Literal string undefined as ID` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 19 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_20 - Negative decimal -1.5 as ID` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 20 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_21 - Very long string ID (255 chars)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 21 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_24 & EXT_02 - Deleted product returns 404` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 22 | `01 - API 1: GET /api/products/:id (FR-06) - TC_PDET_28 - Security SQLi UNION SELECT in :id (SEC-05)` | `BUG-01` | `FR-06` + **Giả định REST** (`api_specification.md` không quy định mã lỗi; giả định `404`/`400` thay cho `200 OK {}`) |
| 23 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_03 - Checkout with empty cart must be rejected (FR-08)` | `BUG-02` | `FR-08` (từ chối checkout khi giỏ hàng trống / cách ly giỏ theo user) |
| 24 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_EXT_02 - Oracle GET /api/cart verifies cart cleared after checkout (FR-08)` | `BUG-03` | `FR-08` ("Sau thanh toán thành công, giỏ hàng được xóa") |
| 25 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_EXT_03 - Immediate 2nd checkout after cart cleared must fail (FR-08)` | `BUG-02` | `FR-08` (từ chối checkout khi giỏ hàng trống / cách ly giỏ theo user) |
| 26 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_EXT_01_Oracle - Oracle GET /api/orders/my-orders verifies server recalculated real total` | `BUG-04` | `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận `total_amount` sai/giả mạo từ client") |
| 27 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_05_Oracle - Oracle GET /api/orders/my-orders ensures no negative total_amount stored` | `BUG-04` | `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận `total_amount` sai/giả mạo từ client") |
| 28 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_10 - Empty shipping_address '' rejected (BVA)` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 29 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_11 - Whitespace-only shipping_address '   ' rejected (BVA)` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 30 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_14 - Missing shipping_address field rejected` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 31 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_16 - Empty JSON body {} rejected` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 32 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_07 - Non-numeric string total_amount (&quot;abc&quot;)` | `BUG-04` | `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận `total_amount` sai/giả mạo từ client") |
| 33 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_08 - Null total_amount` | `BUG-04` | `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận `total_amount` sai/giả mạo từ client") |
| 34 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_15 - Non-string numeric shipping_address (12345)` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 35 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_17 - JSON array body [] instead of object` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 36 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_19 - Very large total_amount (999999999999)` | `BUG-04` | `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận `total_amount` sai/giả mạo từ client") |
| 37 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_20 - Boolean shipping_address (true)` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 38 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_21 - Null shipping_address` | `BUG-05` | `FR-08` + **Giả định REST** (yêu cầu body JSON object & `shipping_address` chuỗi hợp lệ, từ chối rỗng/sai kiểu/`[]`/`{}` với `400`) |
| 39 | `02 - API 2: POST /api/checkout (FR-08) - TC_CHK_EXT_04 - Cart isolation: User B with empty cart cannot checkout User A cart` | `BUG-02` | `FR-08` (từ chối checkout khi giỏ hàng trống / cách ly giỏ theo user) |
| 40 | `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10) - TC_ORD_EXT_06 - Normal user attempts to confirm OWN order via admin endpoint (SEC-03 RBAC)` | `BUG-06` | `SEC-03`, `FR-12`, `FR-18` (bắt buộc `role = "admin"`, user thường phải nhận `403`) |
| 41 | `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10) - TC_ORD_EXT_01 - Cross-API: User tries to cancel Order E while in shipping (FR-10)` | `BUG-07` | `FR-10` ("Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy") |
| 42 | `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10) - TC_ORD_EXT_01_Oracle - Verify Order E stays shipping after user cancel attempt` | `BUG-07` | `FR-10` ("Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy") |
| 43 | `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10) - TC_ORD_13 - Invalid transition from final state canceled -> delivered (FR-10)` | `BUG-08` | `FR-10`, `FR-18` ("`canceled` là trạng thái kết thúc — không được phép chuyển sang trạng thái khác") |
| 44 | `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10) - TC_ORD_12_Oracle - Verify Order B remains canceled` | `BUG-08` | `FR-10`, `FR-18` ("`canceled` là trạng thái kết thúc — không được phép chuyển sang trạng thái khác") |

---

## 5. Bảng truy vết đầy đủ 132 Test Cases (`Step 1` + `Step 3`)

| Case ID | API | Audit Status | Tiêu đề thiết kế | Ánh xạ Postman / CSV / Ghi chú | Kết quả thực thi |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `TC_PDET_01` | API 1 (`GET /api/products/:id`) | VALID | Fetch existing product ID 1 | Postman: `TC_PDET_01 & 33-37 - Get product ID 1 + Single-Object Schema validation` | Executed (Main) — PASS |
| `TC_PDET_02` | API 1 (`GET /api/products/:id`) | VALID | Fetch existing product ID 2 | Merged in `TC_PDET_EXT_01` (`pm.sendRequest` loop ID 1..5) | Executed (Main) — PASS |
| `TC_PDET_03` | API 1 (`GET /api/products/:id`) | VALID | Fetch maximum existing seeded product ID | Merged in `TC_PDET_EXT_01` (max seeded ID 5) | Executed (Main) — PASS |
| `TC_PDET_04` | API 1 (`GET /api/products/:id`) | VALID | Fetch boundary ID `max + 1` (first non-existent positive ID) | Postman: `TC_PDET_04 - Boundary ID max+1 returns 404` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_05` | API 1 (`GET /api/products/:id`) | VALID | Non-existent large ID `999999` | Postman: `TC_PDET_05 & 38 - Non-existent ID 999999 returns 404 JSON error` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_06` | API 1 (`GET /api/products/:id`) | VALID | Boundary ID `0` | Postman: `TC_PDET_06 - Boundary ID = 0` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_07` | API 1 (`GET /api/products/:id`) | VALID | Negative boundary ID `-1` | Postman: `TC_PDET_07 - Negative boundary ID = -1` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_08` | API 1 (`GET /api/products/:id`) | VALID | Decimal ID `1.5` | Postman: `TC_PDET_08 - Decimal ID = 1.5` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_09` | API 1 (`GET /api/products/:id`) | VALID | Alphabetic ID `abc` | Postman: `TC_PDET_09 - Non-numeric ID = abc` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_10` | API 1 (`GET /api/products/:id`) | VALID | Boolean literal `true` as ID | Postman: `TC_PDET_10 - Boolean literal ID = true` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_11` | API 1 (`GET /api/products/:id`) | INCOMPLETE | Leading zero numeric ID `01` | Postman: `TC_PDET_11 - Leading zero ID = 01` | Executed (Main) — PASS |
| `TC_PDET_12` | API 1 (`GET /api/products/:id`) | VALID | URL-encoded space `%20` as ID | Postman: `TC_PDET_12 - URL-encoded space (%20) as ID` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_13` | API 1 (`GET /api/products/:id`) | VALID | URL-encoded single quote `%27` as ID | Postman: `TC_PDET_13 - URL-encoded single quote (%27) as ID (SEC-05)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_14` | API 1 (`GET /api/products/:id`) | VALID | Very large 14-digit integer `99999999999999` | Postman: `TC_PDET_14 - Very large integer ID (99999999999999)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_15` | API 1 (`GET /api/products/:id`) | VALID | Beyond JS `MAX_SAFE_INTEGER` (`9007199254740993`) | Postman: `TC_PDET_15 - Beyond MAX_SAFE_INTEGER (9007199254740993)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_16` | API 1 (`GET /api/products/:id`) | VALID | Empty ID (`/api/products/`) hits list route | Postman: `TC_PDET_16 - Empty ID (/api/products/) routes to list` | Executed (Main) — PASS |
| `TC_PDET_17` | API 1 (`GET /api/products/:id`) | VALID | Special characters `@#$` in ID | Postman: `TC_PDET_17 - Special characters @#$ in ID` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_18` | API 1 (`GET /api/products/:id`) | VALID | Literal string `null` as ID | Postman: `TC_PDET_18 - Literal string null as ID` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_19` | API 1 (`GET /api/products/:id`) | VALID | Literal string `undefined` as ID | Postman: `TC_PDET_19 - Literal string undefined as ID` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_20` | API 1 (`GET /api/products/:id`) | VALID | Negative decimal `-1.5` as ID | Postman: `TC_PDET_20 - Negative decimal -1.5 as ID` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_21` | API 1 (`GET /api/products/:id`) | VALID | Very long string ID (255 characters) | Postman: `TC_PDET_21 - Very long string ID (255 chars)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_22` | API 1 (`GET /api/products/:id`) | VALID | Extra unexpected query parameter with valid ID | Postman: `TC_PDET_22 - Extra unexpected query parameter with valid ID` | Executed (Main) — PASS |
| `TC_PDET_23` | API 1 (`GET /api/products/:id`) | INCOMPLETE | Newly added product is immediately retrievable by ID | Postman: `TC_PDET_23 - Newly added product is immediately retrievable by ID` | Executed (Main) — PASS |
| `TC_PDET_24` | API 1 (`GET /api/products/:id`) | INCOMPLETE | Deleted product is no longer retrievable by ID | Postman: `TC_PDET_24 & EXT_02 - Deleted product returns 404` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_25` | API 1 (`GET /api/products/:id`) | VALID | Boolean SQL injection `1 OR 1=1` in `:id` | Postman: `TC_PDET_25 - Security SQLi boolean (1 OR 1=1) in :id (SEC-05)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_26` | API 1 (`GET /api/products/:id`) | VALID | Quoted boolean SQLi `1' OR '1'='1` in `:id` | Postman: `TC_PDET_26 - Security SQLi quoted boolean (1' OR '1'='1) in :id (SEC-05)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_27` | API 1 (`GET /api/products/:id`) | VALID | Stacked query `1; DROP TABLE products--` in `:id` | Postman: `TC_PDET_27 - Security SQLi stacked DROP TABLE in :id (SEC-05)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_28` | API 1 (`GET /api/products/:id`) | VALID | UNION SELECT payload in `:id` | Postman: `TC_PDET_28 - Security SQLi UNION SELECT in :id (SEC-05)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_29` | API 1 (`GET /api/products/:id`) | VALID | Path traversal `../` targeting admin endpoint | Postman: `TC_PDET_29 - Security Path Traversal (../../api/admin/users)` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_30` | API 1 (`GET /api/products/:id`) | INVALID | XSS payload in `:id` parameter | Excluded in Audit (`INVALID` — SEC-04 is UI scope) | Excluded (`INVALID`) |
| `TC_PDET_31` | API 1 (`GET /api/products/:id`) | VALID | Unsupported `PATCH /api/products/1` | Postman: `TC_PDET_31 - Unsupported PATCH /api/products/1` | Executed (Main) — PASS |
| `TC_PDET_32` | API 1 (`GET /api/products/:id`) | INVALID | Unauthorized `DELETE /api/products/1` without token | Excluded in Audit (`INVALID` — wrong endpoint DELETE) | Excluded (`INVALID`) |
| `TC_PDET_33` | API 1 (`GET /api/products/:id`) | VALID | Verify HTTP 200 and `application/json` Content-Type | Merged in `TC_PDET_01 & 33-37` (200 + JSON Content-Type) | Executed (Main) — PASS |
| `TC_PDET_34` | API 1 (`GET /api/products/:id`) | VALID | Verify response body is a single JSON object (not array) | Merged in `TC_PDET_01 & 33-37` (single object, not array) | Executed (Main) — PASS |
| `TC_PDET_35` | API 1 (`GET /api/products/:id`) | VALID | Verify object contains required product fields | Merged in `TC_PDET_01 & 33-37` (required fields schema) | Executed (Main) — PASS |
| `TC_PDET_36` | API 1 (`GET /api/products/:id`) | VALID | Verify `price` is a positive number (> 0) | Merged in `TC_PDET_01 & 33-37` (`price > 0`) | Executed (Main) — PASS |
| `TC_PDET_37` | API 1 (`GET /api/products/:id`) | VALID | Verify `id` and `category_id` are integers | Merged in `TC_PDET_01 & 33-37` (`id`, `category_id` int) | Executed (Main) — PASS |
| `TC_PDET_38` | API 1 (`GET /api/products/:id`) | VALID | Verify 404 error response JSON structure & no stack trace | Merged in `TC_PDET_05 & 38` (404 JSON without stack trace) | Executed (Main) — FAIL (`BUG-01`) |
| `TC_CHK_01` | API 2 (`POST /api/checkout`) | INCOMPLETE | Checkout with 1 item in cart and matching `total_amount` | Postman: `TC_CHK_01 & 34-35 - Valid checkout with 1 item in cart` | Executed (Main) — PASS |
| `TC_CHK_02` | API 2 (`POST /api/checkout`) | INCOMPLETE | Checkout with multiple items in cart | Postman: `TC_CHK_02 - Checkout with multiple items in cart` | Executed (Main) — PASS |
| `TC_CHK_03` | API 2 (`POST /api/checkout`) | VALID | Checkout with empty cart | Postman: `TC_CHK_03 - Checkout with empty cart must be rejected (FR-08)` | Executed (Main) — FAIL (`BUG-02`) |
| `TC_CHK_04` | API 2 (`POST /api/checkout`) | INCOMPLETE | `total_amount` equals `0` | CSV Runner `DD - API 2` (`TC_CHK_DATA_02`: `totalAmount=0`) | Executed (CSV `-d`) — FAIL (`BUG-04`) |
| `TC_CHK_05` | API 2 (`POST /api/checkout`) | INCOMPLETE | Negative `total_amount` (`-50000`) | Postman: `TC_CHK_05 - Negative total_amount (-50000) check` | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_06` | API 2 (`POST /api/checkout`) | INCOMPLETE | Tampered low `total_amount` (`1`) | Replaced by `TC_CHK_EXT_01` + `TC_CHK_EXT_01_Oracle` (`total_amount=1`) | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_07` | API 2 (`POST /api/checkout`) | VALID | Non-numeric string `total_amount` (`"abc"`) | Postman: `TC_CHK_07 - Non-numeric string total_amount ("abc")` | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_08` | API 2 (`POST /api/checkout`) | VALID | `total_amount` is `null` | Postman: `TC_CHK_08 - Null total_amount` | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_09` | API 2 (`POST /api/checkout`) | INCOMPLETE | Missing `total_amount` key | Postman: `TC_CHK_09 - Missing total_amount key` | Executed (Main) — PASS |
| `TC_CHK_10` | API 2 (`POST /api/checkout`) | VALID | Empty `shipping_address` (`""`) | Postman: `TC_CHK_10 - Empty shipping_address '' rejected (BVA)` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_11` | API 2 (`POST /api/checkout`) | VALID | Whitespace-only `shipping_address` (`"   "`) | Postman: `TC_CHK_11 - Whitespace-only shipping_address '   ' rejected (BVA)` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_12` | API 2 (`POST /api/checkout`) | INCOMPLETE | Very long `shipping_address` (500+ chars) | Postman: `TC_CHK_12 - Very long shipping_address (500+ chars)` | Executed (Main) — PASS |
| `TC_CHK_13` | API 2 (`POST /api/checkout`) | VALID | Vietnamese UTF-8 characters in `shipping_address` | Postman: `TC_CHK_13 - Vietnamese UTF-8 characters in shipping_address` | Executed (Main) — PASS |
| `TC_CHK_14` | API 2 (`POST /api/checkout`) | VALID | Missing `shipping_address` key | Postman: `TC_CHK_14 - Missing shipping_address field rejected` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_15` | API 2 (`POST /api/checkout`) | VALID | Non-string numeric `shipping_address` (`12345`) | Postman: `TC_CHK_15 - Non-string numeric shipping_address (12345)` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_16` | API 2 (`POST /api/checkout`) | VALID | Empty JSON body `{}` | Postman: `TC_CHK_16 - Empty JSON body {} rejected` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_17` | API 2 (`POST /api/checkout`) | VALID | JSON array body `[]` instead of object | Postman: `TC_CHK_17 - JSON array body [] instead of object` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_18` | API 2 (`POST /api/checkout`) | VALID | Extra unexpected field `discount_code` in body | Postman: `TC_CHK_18 - Extra unexpected field discount_code in body` | Executed (Main) — PASS |
| `TC_CHK_19` | API 2 (`POST /api/checkout`) | VALID | Very large `total_amount` (`999999999999`) | Postman: `TC_CHK_19 - Very large total_amount (999999999999)` | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_20` | API 2 (`POST /api/checkout`) | VALID | Boolean `shipping_address` (`true`) | Postman: `TC_CHK_20 - Boolean shipping_address (true)` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_21` | API 2 (`POST /api/checkout`) | VALID | `shipping_address` is `null` | Postman: `TC_CHK_21 - Null shipping_address` | Executed (Main) — FAIL (`BUG-05`) |
| `TC_CHK_22` | API 2 (`POST /api/checkout`) | VALID | Wrong HTTP GET on `/api/checkout` | Postman: `TC_CHK_22 - Wrong HTTP GET on /api/checkout` | Executed (Main) — PASS |
| `TC_CHK_23` | API 2 (`POST /api/checkout`) | VALID | New order starts in `pending` state | Postman: `TC_CHK_23 & 26 & 36 - Oracle GET /api/orders/my-orders verifies pending status & schema` | Executed (Main) — PASS |
| `TC_CHK_24` | API 2 (`POST /api/checkout`) | VALID | Cart becomes empty after successful checkout | Covered by `TC_CHK_EXT_02` (`GET /api/cart` empty after checkout) | Executed (Main) — FAIL (`BUG-03`) |
| `TC_CHK_25` | API 2 (`POST /api/checkout`) | VALID | Immediate second checkout fails after cart cleared | Covered by `TC_CHK_EXT_03` (2nd checkout on empty cart) | Executed (Main) — FAIL (`BUG-02`) |
| `TC_CHK_26` | API 2 (`POST /api/checkout`) | VALID | Created order appears in user's order history | Merged in `TC_CHK_23 & 26 & 36` (order in `my-orders`) | Executed (Main) — PASS |
| `TC_CHK_27` | API 2 (`POST /api/checkout`) | VALID | User can add new items and checkout again after clearing | Postman: `TC_CHK_27 - User can add new item and checkout again` | Executed (Main) — PASS |
| `TC_CHK_28` | API 2 (`POST /api/checkout`) | VALID | Missing `Authorization` header | Postman: `TC_CHK_28 - Missing Authorization header (SEC-02)` | Executed (Main) — PASS |
| `TC_CHK_29` | API 2 (`POST /api/checkout`) | VALID | Invalid JWT string | Postman: `TC_CHK_29 - Invalid JWT token (SEC-02)` | Executed (Main) — PASS |
| `TC_CHK_30` | API 2 (`POST /api/checkout`) | VALID | Malformed header without `Bearer` prefix | Postman: `TC_CHK_30 - Malformed Authorization without Bearer prefix (SEC-02)` | Executed (Main) — PASS |
| `TC_CHK_31` | API 2 (`POST /api/checkout`) | VALID | Tampered JWT signature | Postman: `TC_CHK_31 - Tampered JWT signature (SEC-02)` | Executed (Main) — PASS |
| `TC_CHK_32` | API 2 (`POST /api/checkout`) | INVALID | XSS payload `<img src=x onerror=alert(1)>` in `shipping_address` | Audit `INVALID` (SEC-04 UI scope); raw observation request `TC_CHK_32` run | Excluded as `INVALID` in Audit (Raw Obs: PASS) |
| `TC_CHK_33` | API 2 (`POST /api/checkout`) | VALID | SQLi payload `'); DROP TABLE orders;--` in `shipping_address` | Postman: `TC_CHK_33 - SQLi payload in shipping_address (SEC-05)` | Executed (Main) — PASS |
| `TC_CHK_34` | API 2 (`POST /api/checkout`) | VALID | Verify HTTP 200/201 and `application/json` Content-Type | Merged in `TC_CHK_01 & 34-35` (200/201 + JSON Content-Type) | Executed (Main) — PASS |
| `TC_CHK_35` | API 2 (`POST /api/checkout`) | VALID | Verify response returns created order ID | Merged in `TC_CHK_01 & 34-35` (`orderId` returned) | Executed (Main) — PASS |
| `TC_CHK_36` | API 2 (`POST /api/checkout`) | VALID | Verify `GET /api/orders/my-orders` order schema | Merged in `TC_CHK_23 & 26 & 36` (`my-orders` schema) | Executed (Main) — PASS |
| `TC_CHK_37` | API 2 (`POST /api/checkout`) | VALID | Verify `400` error JSON format on empty cart | Merged in `TC_CHK_03` (`400` error JSON format on empty cart) | Executed (Main) — FAIL (`BUG-02`) |
| `TC_CHK_38` | API 2 (`POST /api/checkout`) | VALID | Verify `401` error JSON format when unauthenticated | Assertion inside `TC_CHK_28` (`401` JSON format) | Executed (Main) — PASS |
| `TC_ORD_01` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Valid transition `pending -> confirmed` | Postman: `TC_ORD_01 - Valid transition pending -> confirmed` | Executed (Main) — PASS |
| `TC_ORD_02` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Valid transition `confirmed -> shipping` | Postman: `TC_ORD_02 - Valid transition confirmed -> shipping` | Executed (Main) — PASS |
| `TC_ORD_03` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Valid transition `shipping -> delivered` | Postman: `TC_ORD_03 - Valid transition shipping -> delivered` | Executed (Main) — PASS |
| `TC_ORD_04` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Valid cancel transition `pending -> canceled` | Postman: `TC_ORD_04 - Valid cancel transition pending -> canceled` | Executed (Main) — PASS |
| `TC_ORD_05` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Valid cancel transition `confirmed -> canceled` | Postman: `TC_ORD_05 - Valid cancel transition confirmed -> canceled (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_06` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Invalid skip transition `pending -> shipping` | Postman: `TC_ORD_06 - Invalid skip transition pending -> shipping (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_07` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid skip transition `pending -> delivered` | Postman: `TC_ORD_07 - Invalid skip transition pending -> delivered (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_08` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid skip transition `confirmed -> delivered` | Postman: `TC_ORD_08 - Invalid skip transition confirmed -> delivered (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_09` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid backward transition `shipping -> confirmed` | CSV Runner `DD - API 3` (`TC_ORD_M12`: `shipping -> confirmed`) | Executed (CSV `-d`) — PASS (`400`) |
| `TC_ORD_10` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Invalid backward transition `delivered -> shipping` | Postman: `TC_ORD_10 - Invalid backward transition delivered -> shipping (FR-10 Final State)` | Executed (Main) — PASS |
| `TC_ORD_11` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Invalid transition from final state `delivered -> canceled` | Postman: `TC_ORD_11 & EXT_03 - Invalid transition delivered -> canceled (FR-10 Final State)` | Executed (Main) — PASS |
| `TC_ORD_12` | API 3 (`PUT /api/admin/orders/:id/status`) | INCOMPLETE | Invalid transition from final state `canceled -> confirmed` | Postman: `TC_ORD_12 - Invalid transition from final state canceled -> confirmed (FR-10)` | Executed (Main) — FAIL (`BUG`) |
| `TC_ORD_13` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid transition from final state `canceled -> delivered` | Postman: `TC_ORD_13 - Invalid transition from final state canceled -> delivered (FR-10)` | Executed (Main) — FAIL (`BUG-08`) |
| `TC_ORD_14` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Self-transition `pending -> pending` | Postman: `TC_ORD_14 - Self-transition pending -> pending (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_15` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid backward transition `confirmed -> pending` | Postman: `TC_ORD_15 - Invalid backward transition confirmed -> pending (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_16` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Out-of-enum status `"shipped"` | Postman: `TC_ORD_16 - Out-of-enum status 'shipped' rejected` | Executed (Main) — PASS |
| `TC_ORD_17` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Out-of-enum status `"done"` | Postman: `TC_ORD_17 - Out-of-enum status "done" rejected` | Executed (Main) — PASS |
| `TC_ORD_18` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Wrong casing `"Confirmed"` | Postman: `TC_ORD_18 - Wrong casing status 'Confirmed' rejected` | Executed (Main) — PASS |
| `TC_ORD_19` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Empty string status `""` | Postman: `TC_ORD_19 - Empty status '' rejected` | Executed (Main) — PASS |
| `TC_ORD_20` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | `null` status value | Postman: `TC_ORD_20 - Null status value rejected` | Executed (Main) — PASS |
| `TC_ORD_21` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Numeric status `1` | Postman: `TC_ORD_21 - Numeric status 1 rejected` | Executed (Main) — PASS |
| `TC_ORD_22` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Array status `["confirmed"]` | Postman: `TC_ORD_22 - Array status ["confirmed"] rejected` | Executed (Main) — PASS |
| `TC_ORD_23` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Empty JSON body `{}` | Postman: `TC_ORD_23 - Empty body {} rejected` | Executed (Main) — PASS |
| `TC_ORD_24` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Non-existent order ID `999999` | Postman: `TC_ORD_24 - Non-existent order ID 999999` | Executed (Main) — PASS |
| `TC_ORD_25` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Boundary order ID `0` | Postman: `TC_ORD_25 - Boundary order ID 0` | Executed (Main) — PASS |
| `TC_ORD_26` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Negative order ID `-1` | Postman: `TC_ORD_26 - Negative order ID -1` | Executed (Main) — PASS |
| `TC_ORD_27` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Non-numeric order ID `abc` | Postman: `TC_ORD_27 - Non-numeric order ID abc` | Executed (Main) — PASS |
| `TC_ORD_28` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Missing `Authorization` header | Postman: `TC_ORD_28 - Missing Authorization header (SEC-02)` | Executed (Main) — PASS |
| `TC_ORD_29` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Invalid JWT token | Postman: `TC_ORD_29 - Invalid JWT token (SEC-02)` | Executed (Main) — PASS |
| `TC_ORD_30` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Normal user attempts to update order status | Covered by `TC_ORD_EXT_06` (normal user updates order status) | Executed (Main) — FAIL (`BUG-06`) |
| `TC_ORD_31` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | SQLi payload in `:id` (`1 OR 1=1`) | Postman: `TC_ORD_31 - Security SQLi in :id (1 OR 1=1) (SEC-05)` | Executed (Main) — PASS |
| `TC_ORD_32` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | SQLi payload in `status` (`confirmed'; DROP TABLE orders;--`) | Postman: `TC_ORD_32 - Security SQLi in status field (SEC-05)` | Executed (Main) — PASS |
| `TC_ORD_33` | API 3 (`PUT /api/admin/orders/:id/status`) | INVALID | Unsupported `DELETE /api/admin/orders/1/status` | Excluded in Audit (`INVALID` — wrong route `DELETE`) | Excluded (`INVALID`) |
| `TC_ORD_34` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Unsupported `POST /api/admin/orders/1/status` | Postman: `TC_ORD_34 - Unsupported POST /api/admin/orders/1/status` | Executed (Main) — PASS |
| `TC_ORD_35` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Verify HTTP 200 and JSON Content-Type on valid update | Covered in `TC_ORD_01`–`05` (`200` + JSON Content-Type) | Executed (Main) — PASS |
| `TC_ORD_36` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Verify `GET /api/admin/orders` order object schema | Covered in `TC_ORD_01_Oracle`–`04_Oracle` (`admin/orders` schema) | Executed (Main) — PASS |
| `TC_ORD_37` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Verify 400 error JSON format on invalid transition/status | Covered in `TC_ORD_06`–`23` (`400` JSON format on invalid transitions) | Executed (Main) — PASS |
| `TC_ORD_38` | API 3 (`PUT /api/admin/orders/:id/status`) | VALID | Verify 403 error JSON format for normal user | Covered in `TC_ORD_EXT_06` (`403` JSON format for normal user) | Executed (Main) — FAIL (`BUG-06`) |
| `TC_PDET_EXT_01` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | Contract - Cross Check | Postman: `TC_PDET_EXT_01 - Cross-check all seeded IDs via pm.sendRequest against listing` | Executed (Main) — PASS |
| `TC_PDET_EXT_02` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | State - Consistency | Postman: `TC_PDET_24 & EXT_02 - Deleted product returns 404` | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_EXT_03` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | Security - Error Leak | Merged in `TC_PDET_13`, `TC_PDET_25`–`28` (SQLi error leak check) | Executed (Main) — FAIL (`BUG-01`) |
| `TC_PDET_EXT_04` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | Auth - Public Robustness | Postman: `TC_PDET_EXT_04 - Public endpoint ignores invalid Authorization header` | Executed (Main) — PASS |
| `TC_PDET_EXT_05` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | Method - Integrity | Postman: `TC_PDET_EXT_05 - Unsupported POST /api/products/1` | Executed (Main) — PASS |
| `TC_PDET_EXT_06` | API 1 (`GET /api/products/:id`) | EXTEND (VALID) | Data-Driven - Coverage | CSV Runner `DD - API 1` (`product_detail_ids.csv` — 7 rows) | Executed (CSV `-d`) — 2 PASS / 5 FAIL (`BUG-01`) |
| `TC_CHK_EXT_01` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | Business - Price Tampering | Postman: `TC_CHK_EXT_01 - Tampered low total_amount = 1 (FR-08)` | Executed (Main) — FAIL (`BUG-04`) |
| `TC_CHK_EXT_02` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | State - Cart Cleared | Postman: `TC_CHK_EXT_02 - Oracle GET /api/cart verifies cart cleared after checkout (FR-08)` | Executed (Main) — FAIL (`BUG-03`) |
| `TC_CHK_EXT_03` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | State - Re-checkout | Postman: `TC_CHK_EXT_03 - Immediate 2nd checkout after cart cleared must fail (FR-08)` | Executed (Main) — FAIL (`BUG-02`) |
| `TC_CHK_EXT_04` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | State - Isolation | Postman: `TC_CHK_EXT_04 - Cart isolation: User B with empty cart cannot checkout User A cart` | Executed (Main) — FAIL (`BUG-02`) |
| `TC_CHK_EXT_05` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | Security - Mass Assignment | Postman: `TC_CHK_EXT_05 - Mass assignment user_id=1 & status='delivered' in checkout body` | Executed (Main) — PASS |
| `TC_CHK_EXT_06` | API 2 (`POST /api/checkout`) | EXTEND (VALID) | Robustness - Malformed JSON | Postman: `TC_CHK_EXT_06 - Malformed raw JSON syntax` | Executed (Main) — PASS |
| `TC_ORD_EXT_01` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | Cross-API - FR-10 | Postman: `TC_ORD_EXT_01 - Cross-API: User tries to cancel Order E while in shipping (FR-10)` | Executed (Main) — FAIL (`BUG-07`) |
| `TC_ORD_EXT_02` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | Spec Ambiguity - FR-10 | Postman: `TC_ORD_EXT_02 - Spec Ambiguity: Admin attempts shipping -> canceled (FR-10)` | Executed (Main) — PASS |
| `TC_ORD_EXT_03` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | State - Oracle Check | Postman: `TC_ORD_11 & EXT_03 - Invalid transition delivered -> canceled (FR-10 Final State)` | Executed (Main) — PASS |
| `TC_ORD_EXT_04` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | Security - JWT Forgery | Postman: `TC_ORD_EXT_04 - Forged unsigned JWT (alg: none, role: admin)` | Executed (Main) — PASS |
| `TC_ORD_EXT_05` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | Security - JWT Tamper | Postman: `TC_ORD_EXT_05 - Security: Tampered JWT payload role=admin rejected (SEC-02)` | Executed (Main) — PASS |
| `TC_ORD_EXT_06` | API 3 (`PUT /api/admin/orders/:id/status`) | EXTEND (VALID) | Security - RBAC Own Order | Postman: `TC_ORD_EXT_06 - Normal user attempts to confirm OWN order via admin endpoint (SEC-03 RBAC)` | Executed (Main) — FAIL (`BUG-06`) |
