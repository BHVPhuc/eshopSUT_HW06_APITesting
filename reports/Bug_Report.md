# Bug Report — EShop API Testing (HW06 — Phúc `23120328`)

Tất cả các bug dưới đây đều **đã được tái hiện trực tiếp** khi chạy Postman/Newman trên local SUT `http://localhost:3000` (xem chi tiết tại [newman-report.html](newman-report.html)).

| Bug ID | Tiêu đề (GitHub Issue Title) | Endpoint | Mức độ | Vi phạm Spec |
| :--- | :--- | :--- | :---: | :--- |
| BUG-01 | `[FR-06] GET /api/products/:id returns 200 OK {} instead of 404/400 for non-existent, boundary, invalid, and SQLi IDs` | `GET /api/products/:id` | Major | `FR-06` |
| BUG-02 | `[FR-08] POST /api/checkout succeeds (200 OK) when shopping cart is empty` | `POST /api/checkout` | Major | `FR-08` |
| BUG-03 | `[FR-08] Shopping cart is not cleared after successful POST /api/checkout` | `POST /api/checkout` -> `GET /api/cart` | Major | `FR-08` |
| BUG-04 | `[FR-08] POST /api/checkout trusts client-supplied total_amount (1 and -50000) instead of recalculating from cart` | `POST /api/checkout` | Critical | `FR-08` |
| BUG-05 | `[FR-08] POST /api/checkout accepts empty, whitespace-only, missing shipping_address, and empty body {}` | `POST /api/checkout` | Major | `FR-08` |
| BUG-06 | `[SEC-03] Missing Admin role check (Broken Access Control) on PUT /api/admin/orders/:id/status` | `PUT /api/admin/orders/:id/status` | Critical | `SEC-03`, `FR-12` |
| BUG-07 | `[FR-10] Normal user can cancel an order via PUT /api/orders/:id/cancel after Admin moved it to shipping` | `PUT /api/orders/:id/cancel` | High | `FR-10` |
| BUG-08 | `[FR-10] Final state canceled is not immutable: PUT /api/admin/orders/:id/status allows canceled -> delivered` | `PUT /api/admin/orders/:id/status` | High | `FR-10`, `FR-18` |

---

## Chi tiết từng Bug (kèm Steps to Reproduce)

### BUG-01: `[FR-06] GET /api/products/:id returns 200 OK {} instead of 404/400 for non-existent, boundary, invalid, and SQLi IDs`
- **Endpoint:** `GET /api/products/:id`
- **Severity:** Major | **Spec Violated:** `FR-06` + **Giả định chuẩn REST** *(lưu ý: `api_specification.md` không quy định mã lỗi HTTP cho `:id` không tồn tại hoặc sai định dạng; nhóm kiểm thử đặt giả định rõ là `404 Not Found` cho ID không tồn tại và `400`/`404` cho ID sai kiểu/biên âm, thay vì trả `200 OK {}`)*
- **Steps to Reproduce:**
  1. Gửi `GET http://localhost:3000/api/products/999999` (`TC_PDET_05`), `GET /api/products/6` (`max + 1`, `TC_PDET_04`), `GET /api/products/0` (`TC_PDET_06`), `GET /api/products/-1` (`TC_PDET_07`).
  2. Gửi `GET /api/products/1.5` (`TC_PDET_08`), `GET /api/products/abc` (`TC_PDET_09`), `GET /api/products/true` (`TC_PDET_10`), `GET /api/products/%27` (`TC_PDET_13`), và các chuỗi `1%20OR%201%3D1` (`TC_PDET_25`), `..%2F..%2Fapi%2Fadmin%2Fusers` (`TC_PDET_29`).
- **Expected Result:** ID không tồn tại phải trả `404 Not Found` kèm thông báo lỗi; ID sai định dạng (`abc`, `1.5`, `-1`) phải trả `400` hoặc `404`.
- **Actual Result:** Toàn bộ 15 request trên đều trả về **`200 OK`** với body rỗng **`{}`**.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/1 · `../screenshots/issue_bug01_product_detail_200_empty.png`

### BUG-02: `[FR-08] POST /api/checkout succeeds (200 OK) when shopping cart is empty`
- **Endpoint:** `POST /api/checkout`
- **Severity:** Major | **Spec Violated:** `FR-08`
- **Steps to Reproduce:**
  1. Đăng ký và đăng nhập tài khoản mới (`chk_empty_23120328@eshop.com`) có giỏ hàng rỗng.
  2. Gửi `POST http://localhost:3000/api/checkout` với `{"total_amount": 100000, "shipping_address": "123 Le Loi, TP.HCM"}` (`TC_CHK_03`).
- **Expected Result:** Hệ thống phải từ chối (`400 Bad Request`) vì giỏ hàng đang trống.
- **Actual Result:** Trả về **`200 OK`** `{"message":"Checkout successful","orderId":1}` và tạo đơn hàng khi không có sản phẩm nào trong giỏ (tương tự ở `TC_CHK_EXT_03` khi checkout lần 2 liên tiếp).
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/2 · `../screenshots/issue_bug02_empty_cart_checkout.png`

### BUG-03: `[FR-08] Shopping cart is not cleared after successful POST /api/checkout`
- **Endpoint:** `POST /api/checkout` -> `GET /api/cart`
- **Severity:** Major | **Spec Violated:** `FR-08` ("Sau thanh toán thành công, giỏ hàng được xóa")
- **Steps to Reproduce:**
  1. Đăng nhập user (`chk_valid_23120328@eshop.com`), thêm 1 sản phẩm (`id: 1`) bằng `POST /api/cart`.
  2. Gửi `POST /api/checkout` (`TC_CHK_01`) → nhận `200 OK`.
  3. Gọi `GET /api/cart` (`TC_CHK_EXT_02`).
- **Expected Result:** `GET /api/cart` trả về mảng rỗng `[]`.
- **Actual Result:** `GET /api/cart` vẫn trả về nguyên sản phẩm cũ `[{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":1}]`.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/3 · `../screenshots/issue_bug03_cart_not_cleared.png`

### BUG-04: `[FR-08] POST /api/checkout trusts client-supplied total_amount (1 and -50000) instead of recalculating from cart`
- **Endpoint:** `POST /api/checkout` (oracle: `GET /api/orders/my-orders`)
- **Severity:** Critical | **Spec Violated:** `FR-08` ("Backend phải tự tính lại tổng tiền; không chấp nhận giá trị `total_amount` do client gửi lên")
- **Steps to Reproduce:**
  1. Thêm sản phẩm `iPhone 15 Pro Max` (giá `30000000`) vào giỏ hàng của `chk_tamper_23120328@eshop.com`.
  2. Gửi `POST /api/checkout` với `"total_amount": 1` (`TC_CHK_EXT_01`) và một lần khác với `"total_amount": -50000` (`TC_CHK_05`).
  3. Gọi `GET /api/orders/my-orders`.
- **Expected Result:** Đơn hàng lưu trong DB phải có `total_amount = 30000000` hoặc bị từ chối `400`, tuyệt đối không lưu `1` hay `-50000`.
- **Actual Result:** `GET /api/orders/my-orders` ghi nhận đơn hàng được lưu trực tiếp với `"total_amount": 1` và `"total_amount": -50000`.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/4 · `../screenshots/issue_bug04_checkout_total_tampering.png`

### BUG-05: `[FR-08] POST /api/checkout accepts empty, whitespace-only, missing shipping_address, and empty body {}`
- **Endpoint:** `POST /api/checkout`
- **Severity:** Major | **Spec Violated:** `FR-08`
- **Steps to Reproduce:**
  1. Đăng nhập với `Bearer <token>`.
  2. Lần lượt gửi `POST /api/checkout` với `shipping_address: ""` (`TC_CHK_10`), `shipping_address: "   "` (`TC_CHK_11`), thiếu key `shipping_address` (`TC_CHK_14`), và body rỗng `{}` (`TC_CHK_16`).
- **Expected Result:** Tất cả phải bị từ chối với `400 Bad Request`.
- **Actual Result:** Cả 4 request đều trả về **`200 OK`** `{"message":"Checkout successful","orderId":...}`.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/5 · `../screenshots/issue_bug05_checkout_validation.png`

### BUG-06: `[SEC-03] Missing Admin role check (Broken Access Control) on PUT /api/admin/orders/:id/status`
- **Endpoint:** `PUT /api/admin/orders/:id/status`
- **Severity:** Critical | **Spec Violated:** `SEC-03`, `FR-12`, `FR-18`
- **Steps to Reproduce:**
  1. User thường `test@eshop.com` (`role: "user"`) tạo một đơn hàng mới (`Order D`).
  2. Dùng chính `userToken` gọi `PUT http://localhost:3000/api/admin/orders/{{orderDId}}/status` với body `{"status": "confirmed"}` (`TC_ORD_EXT_06`).
- **Expected Result:** Hệ thống phải kiểm tra `role = 'admin'` trong JWT và trả về `403 Forbidden`.
- **Actual Result:** Trả về **`200 OK`** `{"message":"Order status updated"}` và đơn hàng `Order D` thực sự chuyển sang `confirmed` (quan sát trên `GET /api/admin/orders`).
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/6 · `../screenshots/issue_bug06_rbac_order_status.png`

### BUG-07: `[FR-10] Normal user can cancel an order via PUT /api/orders/:id/cancel after Admin moved it to shipping`
- **Endpoint:** `PUT /api/orders/:id/cancel` (cross-API với `PUT /api/admin/orders/:id/status`)
- **Severity:** High | **Spec Violated:** `FR-10` ("Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy")
- **Steps to Reproduce:**
  1. Tạo đơn hàng `Order E`, Admin chuyển lần lượt `pending -> confirmed -> shipping`.
  2. Xác nhận qua `GET /api/admin/orders` đơn đang ở trạng thái `shipping`.
  3. Dùng `userToken` gọi `PUT http://localhost:3000/api/orders/{{orderEId}}/cancel` (`TC_ORD_EXT_01`).
  4. Kiểm tra lại qua `GET /api/admin/orders` (`TC_ORD_EXT_01_Oracle`).
- **Expected Result:** Bị từ chối (`400`/`403`) và đơn hàng giữ nguyên trạng thái `shipping`.
- **Actual Result:** Trả về **`200 OK`** `{"message":"Order canceled successfully"}` và `GET /api/admin/orders` xác nhận trạng thái bị đổi thành `"canceled"`.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/7 · `../screenshots/issue_bug07_user_cancel_shipping.png`

### BUG-08: `[FR-10] Final state canceled is not immutable: PUT /api/admin/orders/:id/status allows canceled -> delivered`
- **Endpoint:** `PUT /api/admin/orders/:id/status` (oracle: `GET /api/admin/orders`)
- **Severity:** High | **Spec Violated:** `FR-10` ("Trạng thái `delivered` và `canceled` là trạng thái kết thúc — không được phép chuyển sang bất kỳ trạng thái nào khác")
- **Steps to Reproduce:**
  1. Tạo đơn hàng `Order B`, Admin chuyển `pending -> canceled` (xác nhận qua `GET /api/admin/orders`).
  2. Admin gọi `PUT http://localhost:3000/api/admin/orders/{{orderBId}}/status` với body `{"status": "delivered"}` (`TC_ORD_13`).
  3. Kiểm tra lại qua `GET /api/admin/orders` (`TC_ORD_12_Oracle`).
- **Expected Result:** Từ chối `400 Bad Request` và đơn vẫn ở `canceled` (tương tự như khi thử `canceled -> confirmed` bị chặn `400`).
- **Actual Result:** Trả về **`200 OK`** `{"message":"Order status updated"}` và `GET /api/admin/orders` cho thấy `Order B` đã chuyển từ `canceled` sang `"delivered"`.
- **GitHub Issue Evidence:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues/8 · `../screenshots/issue_bug08_canceled_to_delivered.png`
