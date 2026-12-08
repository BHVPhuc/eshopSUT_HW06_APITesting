# Main API Testing Report — HW06 (Phúc — `23120328`)

- **Course:** Software Testing — HW06-AI
- **Student:** Phúc (`23120328`)
- **System Under Test (SUT):** EShop Local Backend (`http://localhost:3000`)
- **Assigned APIs:**
  1. **Pool A:** `GET /api/products/:id` *(FR-06: Product Detail View)*
  2. **Pool B:** `POST /api/checkout` *(FR-08: Checkout)*
  3. **Pool C:** `PUT /api/admin/orders/:id/status` *(FR-18 + FR-10: Order Management / Order State Machine)*

---

## 1. Executive Summary & Test Execution Results

Bộ test trong Postman Collection [eshop_hw06.postman_collection.json](../postman/eshop_hw06.postman_collection.json) (**89 collection requests** + **8 sub-requests qua `pm.sendRequest`** = **97 HTTP executions**) đã được thực thi tự động bằng **Newman `6.2.3`** trên backend local `http://localhost:3000` (sau khi khởi động sạch SQLite và giỏ hàng RAM):

| Folder / API Scope | Collection Requests (HTTP Execs) | Failed Assertions | Ghi chú kết quả |
| :--- | :---: | :---: | :--- |
| `00 - Setup & Auth` | 3 (3) | 0 | Đăng nhập Admin/User và trích xuất ID sản phẩm seed thành công |
| `01 - API 1: GET /api/products/:id (FR-06)` | 21 (26) | 15 | Phát hiện mọi ID không tồn tại/sai kiểu/SQLi đều trả `200 OK {}` thay vì `404`/`400` |
| `02 - API 2: POST /api/checkout (FR-08)` | 25 (28) | 9 | Phát hiện checkout khi giỏ trống, giỏ không xóa, lưu `total_amount` giả mạo (`1`, `-50000`), thiếu validation `shipping_address` |
| `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10)` | 40 (40) | 5 | Phát hiện thiếu check role `403`, user hủy được đơn đang `shipping`, trạng thái kết thúc `canceled` chuyển được sang `delivered` |
| **Newman Official Totals (`run.stats`)** | **97 requests** | **29 failed / 90 total (61 passed)** | **0 transport error; 14 fail vi phạm trực tiếp spec (`FR-08`, `FR-10`, `SEC-03`) + 15 fail `BUG-01` theo giả định chuẩn REST (`404`/`400` thay vì `200 OK {}`)** |

> **State Transitions Note (`FR-10`):** `GET /api/products/:id` là endpoint chỉ đọc (stateless) nên *State transitions: N/A for this endpoint*. Với `POST /api/checkout` và `PUT /api/admin/orders/:id/status`, đã kiểm thử trọn vẹn vòng đời đơn hàng (`pending → confirmed → shipping → delivered`, `pending → canceled`), chuyển trạng thái cấm (nhảy cóc, đi lùi, rời trạng thái kết thúc, tự chuyển về chính nó) và kiểm tra chéo với `PUT /api/orders/:id/cancel`.

---

## 2. Postman Features Utilized

1. **Workspaces & Collections:** Tổ chức collection `HW06 EShop API Testing (Phuc - 23120328)` thành 4 folder rõ ràng (`00 - Setup & Auth`, `01 - API 1`, `02 - API 2`, `03 - API 3`).
2. **Environments & Variables:** File [eshop_local.postman_environment.json](../postman/eshop_local.postman_environment.json) quản lý `baseUrl`, `studentId` (`23120328`), `userToken`, `adminToken`, `orderId` cùng Collection Variables cho từng đơn hàng cô lập (`orderAId`–`orderEId`).
3. **Collection-level Pre-request Script:** Tự động gắn header `X-Student-Id` bằng `pm.request.headers.upsert(...)` và `console.log` ra Postman Console trên mọi request.
4. **Test Scripts, JSON Schema & `pm.sendRequest`:** Dùng `pm.test`, `pm.expect`, `pm.response.to.have.jsonSchema(...)` cho single-object schema ở `GET /api/products/:id`, và `pm.sendRequest` để đối chiếu toàn bộ ID seed + dựng dữ liệu giỏ/đơn hàng sạch.
5. **Secondary State Oracles Chaining:** Kết hợp gọi `GET /api/orders/my-orders`, `GET /api/cart` và `GET /api/admin/orders` để xác minh dữ liệu thật trong DB sau mỗi mutation.
6. **Collection Runner Data Files (CSV) & Execution Proof:** Tạo 3 file CSV tại [postman/data/](../postman/data) (`product_detail_ids.csv` — 7 rows, `checkout_partitions.csv` — 6 rows, `order_status_transitions.csv` — 8 rows) và thực thi trực tiếp bằng `newman run -d` trên [eshop_hw06_data_driven.postman_collection.json](../postman/eshop_hw06_data_driven.postman_collection.json), xuất 3 báo cáo [newman-dd-api1.html](newman-dd-api1.html) (2 pass / 5 fail), [newman-dd-api2.html](newman-dd-api2.html) (2 pass / 4 fail), [newman-dd-api3.html](newman-dd-api3.html) (8 pass / 0 fail).
7. **Newman CLI & HTML Reporter:** Chạy bằng `newman run ... -r cli,htmlextra` xuất báo cáo [newman-report.html](newman-report.html). Bảng truy vết đầy đủ từ 132 ca thiết kế (128 ca sau Audit) sang Newman & ma trận `5 × 5` FR-10 xem tại [Test_Traceability_Matrix.md](Test_Traceability_Matrix.md).

---

## 3. AI-Assisted Generation, Audit & Extend Summary

- **Step 1 (Generate):** Sinh **114 test cases** (38 cases/API) theo từng bước EP/BVA → State Machine → Security → Schema.
- **Step 2 (Audit):** Rà soát toàn bộ 114 cases → **94 `VALID`**, **4 `INVALID`** (loại khỏi bộ kế hoạch), **16 `INCOMPLETE`**. Kết hợp **18 ca Extend** cho ra **128 active planned cases** (khớp với sheet Summary trong [HW06_TestCases_Audited_23120328.xlsx](../test-cases/HW06_TestCases_Audited_23120328.xlsx)).
- **Step 3 (Extend):** Bổ sung **18 test cases** (6 cases/API) tại [step3_extended_test_cases.md](../test-cases/step3_extended_test_cases.md) — bao gồm các ca multi-actor (`PUT /api/orders/:id/cancel` khi `shipping`), `canceled -> delivered`, và kiểm tra chéo `total_amount` qua `GET /api/orders/my-orders`.
- **Traceability & 29-Failure Breakdown:** Đối chiếu từng Case ID (`132` / `128`), ma trận `5 × 5` trạng thái đơn hàng và bảng phân loại 29 assertion fail xem tại [Test_Traceability_Matrix.md](Test_Traceability_Matrix.md).
- Chi tiết nhật ký tiếng Việt & AI Critique xem tại [AI_Audit_Report.md](AI_Audit_Report.md).

---

## 4. Summary of Reproduced Defects

Tổng cộng **8 lỗi thật (`BUG-01` – `BUG-08`)** đã được tái hiện tại [Bug_Report.md](Bug_Report.md):
- **Critical (2):** `POST /api/checkout` tin tưởng `total_amount` giả (`1`, `-50000`) từ client (`FR-08`); `PUT /api/admin/orders/:id/status` thiếu kiểm tra `role = 'admin'` cho phép user thường tự duyệt đơn (`SEC-03`).
- **High (2):** User thường hủy được đơn hàng đang `shipping` qua `PUT /api/orders/:id/cancel` (`FR-10`); trạng thái kết thúc `canceled` vẫn cho chuyển sang `delivered` (`FR-10`).
- **Major (4):** `GET /api/products/:id` trả `200 {}` cho mọi ID không tồn tại/sai kiểu/SQLi (`FR-06`); `POST /api/checkout` cho thanh toán khi giỏ trống (`FR-08`), không xóa giỏ sau thanh toán (`FR-08`), và chấp nhận `shipping_address` rỗng/thiếu hoặc `{}` (`FR-08`).
