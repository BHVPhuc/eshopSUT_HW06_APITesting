# Step 3 — Extended Test Cases (Phúc — 23120328)

Bổ sung **6 test cases mới cho mỗi API** (**18 test cases tổng cộng**) tập trung vào các kịch bản đối chiếu chéo dữ liệu, state oracle, mass assignment và quy tắc đa tác nhân (2 actor / 2 endpoint) mà AI ở Step 1 đã bỏ sót hoặc chưa kiểm chứng đầy đủ.

---

## API 1: `GET /api/products/:id` (FR-06)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Why AI Missed It | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| TC_PDET_EXT_01 | Contract - Cross Check | Cross-check detail fields against `GET /api/products` across all seed IDs | Loop all IDs from `GET /api/products` -> `GET /api/products/:id` | 200 | Every field (`id`, `name`, `price`, `description`, `imageUrl`, `category_id`) matches the corresponding list item | AI only tested static ID `1` and `2` without cross-verifying data consistency against the listing endpoint | FR-06, FR-05 |
| TC_PDET_EXT_02 | State - Consistency | Deleted product returns 404 after admin deletion | Setup: admin creates temp product -> `DELETE /api/products/:id` -> `GET /api/products/:id` | 404 | Returns `404` Not Found with clean JSON error | Step 1 lacked full setup/cleanup lifecycle for verifying deletion consistency on `:id` | FR-06, FR-15 |
| TC_PDET_EXT_03 | Security - Error Leak | SQLi payload does not expose raw SQLite error or HTML stack trace | `GET /api/products/1%27%3B%20SELECT%20sqlite_version()%3B--` | 400 | No `SQLITE_ERROR`, `syntax error`, or `<html>` leaked (`Giả định: 400/404`) | AI focused on `OR 1=1` and `DROP TABLE` without asserting absence of HTML/SQLite error leaks | SEC-05 |
| TC_PDET_EXT_04 | Auth - Public Robustness | Public endpoint ignores invalid/expired `Authorization` header | `GET /api/products/1` with `Authorization: Bearer invalid.token.123` | 200 | Returns `200` product object without mistakenly rejecting public read | AI strictly separates public vs protected routes and skips negative auth-header resilience on public endpoints | FR-06 |
| TC_PDET_EXT_05 | Method - Integrity | Unsupported `POST /api/products/1` does not overwrite product | `POST /api/products/1` with `{"name": "Hacked"}` | 404 | Rejected (`404`/`405`, `Giả định: 404/405`); product 1 remains intact | Step 1 only checked `PATCH`, omitting `POST` on the single-resource `:id` path | FR-06 |
| TC_PDET_EXT_06 | Data-Driven - Coverage | Data-driven CSV schema check across all product IDs & boundary IDs | Collection Runner CSV (`product_detail_ids.csv`) | 200 | Every CSV row matches expected status and object/error JSON schema | Single-pass AI generation produces fixed rows instead of parameterized Collection Runner datasets | FR-06 |

---

## API 2: `POST /api/checkout` (FR-08)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Why AI Missed It | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| TC_CHK_EXT_01 | Business - Price Tampering | Client sends tampered `total_amount: 1` and `-100` -> verify stored order total via oracle | Add item (`prod1Price`) -> `POST /api/checkout` (`total_amount: 1`) -> `GET /api/orders/my-orders` | 200 | Stored order's `total_amount` MUST equal real cart total (`prod1Price`), never `1` or `-100` (FR-08) | Step 1 `TC_CHK_06` lacked the secondary `GET /api/orders/my-orders` oracle check to catch server trusting client total | FR-08 |
| TC_CHK_EXT_02 | State - Cart Cleared | Verify cart is cleared via `GET /api/cart` immediately after checkout | `POST /api/checkout` -> `GET /api/cart` | 200 | `GET /api/cart` must return `[]` after successful checkout (FR-08) | AI relied only on checkout `200` response without chaining `GET /api/cart` to verify side effect | FR-08 |
| TC_CHK_EXT_03 | State - Re-checkout | Immediate 2nd `POST /api/checkout` after cart was cleared | Successful checkout -> immediate 2nd `POST /api/checkout` | 400 | Rejected (`400`, `Giả định: 400`) because cart is now empty; no duplicate order created | If checkout fails to clear cart, a 2nd checkout succeeds — AI rarely connects two sequential checkouts | FR-08 |
| TC_CHK_EXT_04 | State - Isolation | User A's cart items do not allow User B to checkout | User A adds item -> User B calls `POST /api/checkout` | 400 | User B checkout rejected (empty cart); User A cart unaffected | Multi-actor isolation scenarios require setting up two users, which AI omits by default | FR-08 |
| TC_CHK_EXT_05 | Security - Mass Assignment | Client injects `user_id` of another user and `status: "delivered"` in checkout body | `POST /api/checkout` with `{"total_amount": 100000, "shipping_address": "123 Le Loi", "user_id": 1, "status": "delivered"}` -> `GET /api/orders/my-orders` | 200 | Order belongs to authenticated user (not `user_id: 1`) and `status` MUST be `"pending"`, not `"delivered"` | AI checked generic unknown field `discount` (`TC_CHK_18`) but missed privilege/state mass-assignment fields | FR-08, FR-10 |
| TC_CHK_EXT_06 | Robustness - Malformed JSON | Raw syntax-invalid JSON body (`{"total_amount":`) | `POST /api/checkout` with raw body `{"total_amount":` | 400 | Returns `400` JSON error without leaking HTML `SyntaxError` stack trace | AI generates valid-syntax negative values rather than broken transport-level JSON payloads | FR-08 |

---

## API 3: `PUT /api/admin/orders/:id/status` (FR-18 + FR-10)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Why AI Missed It | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| TC_ORD_EXT_01 | Cross-API - FR-10 | Order moved to `shipping` by admin cannot be canceled by user | Admin sets order to `shipping` -> User calls `PUT /api/orders/{{orderId}}/cancel` -> `GET /api/admin/orders` | 400 | User cancel MUST be rejected (`400`/`403`) and order stays `shipping` (FR-10) | Requires 2 actors (Admin + User) and 2 endpoints (`PUT .../status` + `PUT .../cancel`), which single-API prompts miss | FR-10 |
| TC_ORD_EXT_02 | Spec Ambiguity - FR-10 | Admin attempts `shipping -> canceled` transition | Order in `shipping` -> Admin calls `PUT /api/admin/orders/{{orderId}}/status` `{"status": "canceled"}` | 400 | Record actual behavior; spec only states user cannot cancel at `shipping` (logged under *Spec ambiguities*; `Giả định: 400`) | AI assumed uniform cancellation rules without spotting the FR-10 ambiguity between user vs admin cancel at `shipping` | FR-10, FR-18 |
| TC_ORD_EXT_03 | State - Oracle Check | Verify `delivered -> canceled` and `canceled -> confirmed` keep DB state unchanged | Move order to `delivered` (and another to `canceled`) -> attempt illegal transition -> `GET /api/admin/orders` | 400 | Rejected (`400`) AND `GET /api/admin/orders` proves final state remains unchanged | Step 1 checked status code only without re-reading `GET /api/admin/orders` to prove immutability | FR-10 |
| TC_ORD_EXT_04 | Security - JWT Forgery | Unsigned JWT (`alg: "none"`, `role: "admin"`) | Forge unsigned admin token -> `PUT /api/admin/orders/{{orderId}}/status` | 401 | Rejected (`401`/`403`); order status unchanged | AI only generated generic malformed token strings and missed `alg: none` signature-bypass testing | SEC-02, SEC-03 |
| TC_ORD_EXT_05 | Security - JWT Tamper | Normal user JWT with base64 payload modified to `role: "admin"` | Tamper `userToken` payload -> `PUT /api/admin/orders/{{orderId}}/status` | 401 | Rejected (`401`/`403`) on signature mismatch | AI missed explicit payload-tampering escalation tests against JWT verification | SEC-02, SEC-03 |
| TC_ORD_EXT_06 | Security - RBAC Own Order | Normal user tries to confirm their OWN newly created order via admin endpoint | User creates order -> User calls `PUT /api/admin/orders/{{ownOrderId}}/status` `{"status": "confirmed"}` | 403 | Must return `403 Forbidden` even for the order owner (`SEC-03`, `FR-12`) | AI checked generic normal-user RBAC without explicitly testing ownership-vs-role confusion on the user's own order | FR-12, SEC-03 |
