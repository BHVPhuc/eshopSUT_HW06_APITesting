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

## 1b. Nhật ký tương tác AI — Step 4–6 (Thực thi, Bug/Issues, CI/CD, Truy vết & Hoàn thiện)

### Tương tác #4 — Lưu sơ đồ kiến trúc, hướng dẫn Postman & chụp bằng chứng ban đầu
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 11:46–12:17 (UTC+7)`
- **Prompt của sinh viên:**
  > Kiểm tra các task còn thiếu theo plan của Phúc; lưu sơ đồ kiến trúc AI Test Generator tự vẽ, chụp lại kết quả CI/CD GitHub Actions, và hướng dẫn chi tiết cách import/chạy Postman Desktop để chụp ảnh Console hiển thị `X-Student-Id`.
- **Kết quả AI trả về:** Lưu [architecture_diagram.png](../agent-skill/architecture_diagram.png), cập nhật [README.md](../README.md), hướng dẫn chạy Postman Desktop để sinh viên tự thực hiện và chụp ảnh [postman_console_x_student_id.png](../screenshots/postman_console_x_student_id.png) (`X-Student-Id: 23120328` trên `http://localhost:3000/api/login`).

### Tương tác #5 — Tạo GitHub Issues (`BUG-01`–`BUG-08`) kèm ảnh bằng chứng Newman
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 12:19–12:42 (UTC+7)`
- **Prompt của sinh viên:**
  > Tiến hành tạo 8 GitHub Issues cho `BUG-01` – `BUG-08` trong `Bug_Report.md`, trích xuất ảnh bằng chứng từ `newman-report.html` nhúng vào từng Issue, chụp lại 8 trang Issue và đồng bộ thêm sang repo nhóm `kqanGit/eshop-sut`.
- **Kết quả AI trả về:**
  - Trích xuất `evidence_bug01.png` – `evidence_bug08.png` từ [newman-report.html](newman-report.html) (hiển thị URL `http://localhost:3000`, status code, response body và AssertionError).
  - Tạo & cập nhật 8 Issues `#1`–`#8` trên repo cá nhân `BHVPhuc/eshopSUT_HW06_APITesting` kèm ảnh bằng chứng, chụp lại 8 ảnh [issue_bug01_product_detail_200_empty.png](../screenshots/issue_bug01_product_detail_200_empty.png) – [issue_bug08_canceled_to_delivered.png](../screenshots/issue_bug08_canceled_to_delivered.png).
  - Tạo đồng bộ 8 Issues `#202`–`#209` gắn nhãn `Phúc`, `HW06`, `FR-06`/`FR-08` trên repo chung `kqanGit/eshop-sut`.

### Tương tác #6 — Chấm điểm nghiêm khắc & bổ sung tuyên bố AI / bảng Assessment Template
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 12:45–12:48 (UTC+7)`
- **Prompt của sinh viên:**
  > Đóng vai giảng viên nghiêm khắc đánh giá điểm bài làm theo rubric HW06 và bổ sung các mục còn thiếu trước khi đóng gói nộp bài.
- **Kết quả AI trả về:** Đề xuất điểm tự đánh giá nghiêm khắc **`91/100`** (`27 + 28 + 28 + 8`), bổ sung tuyên bố bắt buộc Section 9 vào [AI_Audit_Report.md](AI_Audit_Report.md), gỡ mục chưa có bằng chứng khỏi [Main_Report.md](Main_Report.md), và thêm bảng Assessment Template Section 15 vào [README.md](../README.md).

### Tương tác #7 — Chuẩn hóa CI/CD đủ 3 API, thực thi CSV Data-Driven & lập bảng truy vết 132/128
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 13:00–13:12 (UTC+7)`
- **Prompt của sinh viên:**
  > Chỉnh sửa 3 điểm trước khi nộp: (1) bỏ giới hạn `--folder` trong CI/CD để có 1 run pass đủ 3 API và 1 run fail đúng 1 test case; (2) lập bảng đối chiếu từng case với kết quả Newman & chạy thực tế 3 file CSV; (3) thống nhất số liệu `132` thiết kế / `128` hoạt động sau audit và làm rõ giả định REST ở `BUG-01`.
- **Kết quả AI trả về:**
  - Tạo [eshop_hw06_ci_regression.postman_collection.json](../postman/eshop_hw06_ci_regression.postman_collection.json), cập nhật [.github/workflows/api-tests.yml](../.github/workflows/api-tests.yml), chạy thật commit fail đúng 1 case (`f918e5e`, run `47999331136`: `61` requests / `54` assertions / `1` fail) và commit pass đủ 3 API (`973365b`, run `47999535170`: `Success`), cập nhật [ci_fail_commit.png](../screenshots/ci_fail_commit.png), [ci_pass_commit.png](../screenshots/ci_pass_commit.png) và [CICD_Report.md](CICD_Report.md).
  - Tạo [eshop_hw06_data_driven.postman_collection.json](../postman/eshop_hw06_data_driven.postman_collection.json), chạy `newman -d` xuất [newman-dd-api1.html](newman-dd-api1.html), [newman-dd-api2.html](newman-dd-api2.html), [newman-dd-api3.html](newman-dd-api3.html).
  - Sinh bảng truy vết [Test_Traceability_Matrix.md](Test_Traceability_Matrix.md) và làm rõ giả định REST của `BUG-01` trong [Main_Report.md](Main_Report.md) và [Bug_Report.md](Bug_Report.md).

### Tương tác #8 — Tự động hóa 100% (`128/128`) ca hợp lệ & phủ đủ `25/25` ô ma trận API 3
- **Công cụ AI:** Antigravity (Gemini)
- **Ngày giờ:** `2026-12-08 13:28–13:36 (UTC+7)`
- **Prompt của sinh viên:**
  > Bổ sung toàn bộ phần test còn thiếu của Phúc (40 ca Design-Only và 13 ô trạng thái còn thiếu trong ma trận 5×5 API 3, bao gồm `confirmed -> canceled`), chạy lại Newman, cập nhật báo cáo và đóng gói lại ZIP nộp bài.
- **Kết quả AI trả về:**
  - Mở rộng [order_status_transitions.csv](../postman/data/order_status_transitions.csv) lên đủ `25` cặp (`TC_ORD_M01`–`TC_ORD_M25`) và chạy lại [newman-dd-api3.html](newman-dd-api3.html) (`25` iterations, `160` HTTP requests, `24` pass / `1` fail `BUG-08`).
  - Bổ sung 39 request còn thiếu (`API 1 +10`, `API 2 +17`, `API 3 +12`) vào [eshop_hw06.postman_collection.json](../postman/eshop_hw06.postman_collection.json), chạy lại [newman-report.html](newman-report.html) đạt **`152` HTTP requests, `129` assertions (`85` pass / `44` fail)** — phủ **100% (`128/128`)** ca hợp lệ sau audit (`0` Design-Only), cập nhật lại toàn bộ báo cáo, PDF và [23120328_HW06_AI_API_091.zip](../../23120328_HW06_AI_API_091.zip).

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

---

## Phụ lục. Nhật ký hỗ trợ của OpenAI Codex

Công cụ AI dùng trong các lượt dưới đây là OpenAI Codex. Ngày ghi nhận theo phiên làm việc là 08/12/2026 (UTC+7). Các yêu cầu được trích nguyên văn và kết quả được tóm lược.

### Tương tác #9

> kiểm tra lại HW06 tôi đã đầy đủ theo plan với vai trò làm Phúc

Đối chiếu bài với kế hoạch của Phúc. Chỉ ra phạm vi CI, bằng chứng chạy test và số liệu cần đồng bộ.

### Tương tác #10

> kiểm tra lại giúp tôi

Kiểm tra bản ZIP sau cập nhật. Xác nhận đã có bảng truy vết và báo cáo CSV, đồng thời ghi nhận các ca còn ở mức thiết kế.

### Tương tác #11

> dò lại giúp tôi

Xác nhận đã có bằng chứng chạy cho 25 cặp trạng thái. Phát hiện báo cáo CI còn số cũ và bộ CSV mới chỉ kiểm tra mã HTTP.

### Tương tác #12

> chỉnh lại cho tôi rồi đóng gói đi

Cập nhật số liệu CI, bổ sung đọc lại trạng thái đơn và chạy Newman trên backend cục bộ tách riêng. Kết quả 24/25 ca pass, 73/75 assertion pass. Đóng gói và kiểm tra ZIP.

### Tương tác #13

> kiểm tra đánh giá điểm lại giúp tôi

Ước lượng 90/100 theo thang 30–30–30–10. Phát hiện dòng truy vết TC_ORD_26 trỏ sai request và nhật ký AI cần ghi nhận Codex.

### Tương tác #14

> kiểm tra đóng gói cho tôi

Sửa bảng truy vết TC_ORD_26 theo request và báo cáo Newman hiện có. Bổ sung nhật ký Codex vào AI Audit và kiểm tra lại ZIP.
