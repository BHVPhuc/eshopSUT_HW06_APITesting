# AI Audit Report — HW06 API Testing (Phúc — `23120328`)

- **Sinh viên:** Phúc (`23120328`)
- **Môn học:** Kiểm thử Phần mềm (Software Testing) — HW06-AI
- **SUT:** EShop (`http://localhost:3000`)
- **3 API phụ trách:**
  1. `GET /api/products/:id` *(FR-06)*
  2. `POST /api/checkout` *(FR-08)*
  3. `PUT /api/admin/orders/:id/status` *(FR-18 + FR-10)*

> **AI Usage Declaration (Mandatory — Section 9):** *"I use AI tools for the following tasks:"* hỗ trợ phân tích đặc tả `api_specification.md` + `README.md`, sinh bộ test case sơ bộ theo từng bước EP/BVA → State Machine → Security → Schema cho 3 API (`GET /api/products/:id`, `POST /api/checkout`, `PUT /api/admin/orders/:id/status`), và hỗ trợ chuyển đổi kịch bản kiểm thử đã kiểm duyệt sang Postman Collection JSON.

---

## 1. Nhật ký tương tác AI — Step 1 (Sinh test case)

### Tương tác #1 — API 1 (`GET /api/products/:id`)
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 11:30 (UTC+7)`
- **Tài liệu đính kèm:** `eshop-sut/api_specification.md` (Mục 3.2) và `eshop-sut/README.md` (FR-06, FR-15, SEC-05).
- **Prompt của sinh viên:**
  > Mình đang làm bài kiểm thử API cho hệ thống EShop. Dựa vào `api_specification.md` (mục 3.2) và `README.md` (FR-06, SEC-05), hãy giúp mình phân tích và tạo test case cho endpoint `GET /api/products/:id` theo từng bước:
  > 1. Liệt kê path param `:id` và cấu trúc 1 object sản phẩm trả về.
  > 2. Chia phân vùng tương đương (EP) và giá trị biên (BVA) cho `:id`: ID hợp lệ, `max + 1`, `0`, `-1`, số thực `1.5`, chữ cái `abc`, `true`, `01`, khoảng trắng `%20`, số cực lớn và đường dẫn rỗng `/api/products/`.
  > 3. Nhận xét API này có chuyển đổi trạng thái (state transition) không, nếu chỉ đọc thì ghi N/A.
  > 4. Bổ sung case bảo mật như SQL Injection trên `:id` (`SEC-05`), path traversal (`../`) và sai HTTP method.
  > 5. Kiểm tra `Content-Type` JSON và schema là một object đơn (không phải mảng).
  > Viết thành bảng Markdown khoảng 35–40 test cases. Chỗ nào tài liệu không nói rõ mã lỗi thì ghi chú `"Giả định: ..."`.
- **Kết quả AI trả về:** Sinh được **38 test cases** (`TC_PDET_01` – `TC_PDET_38`), lưu tại [step1_api1_product_detail_raw.md](../test-cases/step1_api1_product_detail_raw.md).

### Tương tác #2 — API 2 (`POST /api/checkout`)
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 11:31 (UTC+7)`
- **Tài liệu đính kèm:** `eshop-sut/api_specification.md` (Mục 4.1–4.4) và `eshop-sut/README.md` (FR-08, FR-10, SEC-02, SEC-04, SEC-05).
- **Prompt của sinh viên:**
  > Tiếp tục giúp mình tạo test case cho API `POST /api/checkout` dựa theo `api_specification.md` và `README.md` (FR-08, FR-10, SEC-02, SEC-05). Làm lần lượt theo các bước sau:
  > 1. Xác định header xác thực `Authorization: Bearer <userToken>` và JSON body (`total_amount`, `shipping_address`).
  > 2. Chia phân vùng và biên cho từng trường: giỏ có hàng / giỏ trống, `total_amount` đúng / `0` / số âm / `1` / chuỗi `"abc"` / thiếu, `shipping_address` rỗng / khoảng trắng / chuỗi dài 500+ ký tự / tiếng Việt / thiếu, body `{}`.
  > 3. Thiết kế các case chuyển đổi trạng thái: đơn mới ở `pending`, giỏ hàng phải bị xóa sau checkout (`GET /api/cart`), checkout lần 2 khi giỏ trống.
  > 4. Thêm case bảo mật cho JWT (`SEC-02`: thiếu token, token sai, thiếu chữ `Bearer`) và payload XSS/SQLi trong `shipping_address`.
  > 5. Kiểm tra cấu trúc JSON phản hồi và đối chiếu qua `GET /api/orders/my-orders`.
  > Xuất ra khoảng 35–40 test cases dạng bảng, chỗ nào spec thiếu mã lỗi thì ghi `"Giả định: ..."`.
- **Kết quả AI trả về:** Sinh được **38 test cases** (`TC_CHK_01` – `TC_CHK_38`), lưu tại [step1_api2_checkout_raw.md](../test-cases/step1_api2_checkout_raw.md).

### Tương tác #3 — API 3 (`PUT /api/admin/orders/:id/status`)
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 11:31 (UTC+7)`
- **Tài liệu đính kèm:** `eshop-sut/api_specification.md` (Mục 4.6, 6.2) và `eshop-sut/README.md` (FR-10, FR-12, FR-18, SEC-02, SEC-03, SEC-05).
- **Prompt của sinh viên:**
  > Bây giờ hãy giúp mình tạo bộ test case cho API admin `PUT /api/admin/orders/:id/status` dựa trên `api_specification.md` và `README.md` (FR-10, FR-12, FR-18, SEC-02, SEC-03, SEC-05). Hãy làm theo từng bước:
  > 1. Lập các ca chuyển đổi trạng thái theo sơ đồ FR-10 (5 trạng thái: `pending`, `confirmed`, `shipping`, `delivered`, `canceled`): các bước hợp lệ, nhảy cóc, đi lùi, chuyển từ trạng thái kết thúc `delivered`/`canceled`, và chuyển sang chính trạng thái hiện tại.
  > 2. Áp dụng EP/BVA cho `status` (ngoài tập, sai hoa thường `"Confirmed"`, rỗng, `null`, số) và cho `:id` (`999999`, `0`, `-1`, `abc`).
  > 3. Kiểm tra bảo mật: thiếu token (`401`), token giả, dùng token user thường gọi API admin (`403` theo `SEC-03`), SQL Injection trong `:id` và `status`.
  > 4. Kiểm tra JSON schema trên `GET /api/admin/orders` và định dạng lỗi rõ ràng.
  > Viết khoảng 35–40 test cases dạng bảng nhé.
- **Kết quả AI trả về:** Sinh được **38 test cases** (`TC_ORD_01` – `TC_ORD_38`), lưu tại [step1_api3_order_status_raw.md](../test-cases/step1_api3_order_status_raw.md).

---

## 2. Step 2 — Tự kiểm duyệt kết quả AI (`VALID` / `INVALID` / `INCOMPLETE`)

Chi tiết rà soát toàn bộ 114 test cases được lưu tại [step2_audit_report.md](../test-cases/step2_audit_report.md) và [HW06_TestCases_Audited_23120328.xlsx](../test-cases/HW06_TestCases_Audited_23120328.xlsx).

| API | AI sinh ra | VALID | INVALID | INCOMPLETE | Lý do chỉnh sửa phổ biến |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `GET /api/products/:id` | 38 | 33 | 2 | 3 | Gắn nhầm `SEC-04` (escape UI) để chấm API; test nhầm sang `DELETE /api/products/1`; thiếu setup/cleanup & nhãn `"Giả định: ..."`. |
| `POST /api/checkout` | 38 | 30 | 1 | 7 | Thiếu gọi oracle `GET /api/orders/my-orders` & `GET /api/cart` để kiểm tra tổng tiền thật và xóa giỏ; gắn nhầm `SEC-04`. |
| `PUT /api/admin/orders/:id/status` | 38 | 31 | 1 | 6 | Thiếu oracle `GET /api/admin/orders` sau mỗi bước chuyển trạng thái; thiếu precondition tạo đơn từng bước; route method chưa chuẩn. |
| **Tổng cộng** | **114** | **94** | **4** | **16** | |

---

## 3. Step 3 — Bổ sung test case AI bỏ sót (6 cases/API = 18 cases)

Danh sách đầy đủ và giải thích lý do AI bỏ sót được lưu tại [step3_extended_test_cases.md](../test-cases/step3_extended_test_cases.md):
- **`GET /api/products/:id` (`TC_PDET_EXT_01`–`06`):** Đối chiếu chéo mọi ID seed với `GET /api/products`, kiểm tra sản phẩm đã xóa trả `404`, kiểm tra không lộ lỗi SQLite, gửi token lỗi vào API public, thử `POST /api/products/1`, và chạy data-driven CSV.
- **`POST /api/checkout` (`TC_CHK_EXT_01`–`06`):** Bắt lỗi lưu `total_amount = 1` / `-50000` qua `GET /api/orders/my-orders`, kiểm tra `GET /api/cart` sau checkout, checkout lần 2 khi giỏ rỗng, cách ly giỏ giữa 2 user, mass assignment `user_id` & `status: "delivered"`, và JSON lỗi cú pháp thô.
- **`PUT /api/admin/orders/:id/status` (`TC_ORD_EXT_01`–`06`):** Cross-API user hủy đơn đang `shipping` qua `PUT /api/orders/:id/cancel` (`FR-10`), `shipping -> canceled` (*Spec ambiguity*), kiểm chứng trạng thái kết thúc bất biến qua `GET /api/admin/orders`, JWT giả `alg: none`, sửa payload JWT `role: "admin"`, và user thường tự duyệt đơn của chính mình (`403`).

---

## 4. AI Critique (Nhận xét quá trình làm việc với AI)

Khi dùng AI sinh test case cho 3 API của EShop, điểm mạnh nhất là AI tạo nhanh bộ khung 114 test cases theo đúng kỹ thuật EP/BVA và sơ đồ trạng thái cơ bản. Tuy nhiên, lúc tự đối chiếu với `README.md`, tôi thấy AI vẫn mắc nhiều thiếu sót nên không thể dùng thẳng mà thiếu bước kiểm duyệt. Thứ nhất, vì `api_specification.md` không ghi rõ mã lỗi và JSON phản hồi, AI hay tự đoán status code mà quên ghi chú giả định, đồng thời chỉ kiểm tra mã `200` của `POST /api/checkout` hay `PUT .../status` mà bỏ qua bước gọi oracle (`GET /api/orders/my-orders`, `GET /api/cart`, `GET /api/admin/orders`) để kiểm tra dữ liệu thật trong DB. Thứ hai, AI dễ nhầm phạm vi quy định bảo mật, như gắn `SEC-04` (escape XSS trên giao diện UI) vào kết quả pass/fail của API. Thứ ba, AI bỏ sót các ca liên kết nhiều API hoặc nhiều vai trò — đây lại chính là những ca giúp tìm ra các bug nặng nhất khi chạy Newman như `POST /api/checkout` lưu thẳng `total_amount = 1`, giỏ hàng không bị xóa sau checkout (`FR-08`), user thường đổi được trạng thái đơn (`SEC-03`), user hủy được đơn đang `shipping` (`FR-10`), hay trạng thái `canceled` vẫn chuyển tiếp được sang `delivered`. Nguyên nhân là khi hỏi từng endpoint riêng, AI thường xét từng request đơn lẻ thay vì xâu chuỗi trạng thái chéo. Bài học rút ra là AI giúp lên khung nhanh nếu biết dẫn từng bước, nhưng người kiểm thử vẫn giữ vai trò thiết kế oracle, xử lý điểm mờ đặc tả và nghĩ ra các ca tấn công nghiệp vụ sâu.
