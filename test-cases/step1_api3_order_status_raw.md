# Step 1 (AI Generated Raw Test Cases) — API 3: `PUT /api/admin/orders/:id/status`

- **Endpoint:** `PUT /api/admin/orders/:id/status`
- **Requirement:** FR-18 (Admin Order Management), FR-10 (Order State Machine), FR-12, SEC-02, SEC-03, SEC-05
- **Authentication:** Required (`Authorization: Bearer <adminToken>`, `role = 'admin'`)
- **Generated Count:** 38 test cases (`TC_ORD_01` – `TC_ORD_38`)

---

## 1. Spec & Parameter Summary
- **Method & Path:** `PUT /api/admin/orders/:id/status`
- **Path Parameter:** `:id` (order ID)
- **Request Body:** `{"status": "confirmed"}` (valid values: `pending`, `confirmed`, `shipping`, `delivered`, `canceled`)
- **Oracle:** Verify actual persisted order `status` via `GET /api/admin/orders`. Create a fresh order per transition test.

---

## 2. Order State Machine Transitions (FR-10) (`TC_ORD_01` – `TC_ORD_15`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_ORD_01 | State - Valid | Valid transition `pending -> confirmed` | Fresh order (`pending`) -> `{"status": "confirmed"}` | 200 | Status updates to `confirmed` in `GET /api/admin/orders` | FR-10, FR-18 |
| TC_ORD_02 | State - Valid | Valid transition `confirmed -> shipping` | Order (`confirmed`) -> `{"status": "shipping"}` | 200 | Status updates to `shipping` | FR-10, FR-18 |
| TC_ORD_03 | State - Valid | Valid transition `shipping -> delivered` | Order (`shipping`) -> `{"status": "delivered"}` | 200 | Status updates to `delivered` | FR-10, FR-18 |
| TC_ORD_04 | State - Valid | Valid cancel transition `pending -> canceled` | Fresh order (`pending`) -> `{"status": "canceled"}` | 200 | Status updates to `canceled` | FR-10, FR-18 |
| TC_ORD_05 | State - Valid | Valid cancel transition `confirmed -> canceled` | Order (`confirmed`) -> `{"status": "canceled"}` | 200 | Status updates to `canceled` | FR-10, FR-18 |
| TC_ORD_06 | State - Invalid Skip | Invalid skip transition `pending -> shipping` | Fresh order (`pending`) -> `{"status": "shipping"}` | 400 | Rejected with `400`; order remains `pending` | FR-10 |
| TC_ORD_07 | State - Invalid Skip | Invalid skip transition `pending -> delivered` | Fresh order (`pending`) -> `{"status": "delivered"}` | 400 | Rejected with `400`; order remains `pending` | FR-10 |
| TC_ORD_08 | State - Invalid Skip | Invalid skip transition `confirmed -> delivered` | Order (`confirmed`) -> `{"status": "delivered"}` | 400 | Rejected with `400`; order remains `confirmed` | FR-10 |
| TC_ORD_09 | State - Invalid Back | Invalid backward transition `shipping -> confirmed` | Order (`shipping`) -> `{"status": "confirmed"}` | 400 | Rejected with `400`; order remains `shipping` | FR-10 |
| TC_ORD_10 | State - Invalid Back | Invalid backward transition `delivered -> shipping` | Order (`delivered`) -> `{"status": "shipping"}` | 400 | Rejected with `400`; final state `delivered` unchanged | FR-10 |
| TC_ORD_11 | State - Final State | Invalid transition from final state `delivered -> canceled` | Order (`delivered`) -> `{"status": "canceled"}` | 400 | Rejected with `400`; `delivered` is immutable | FR-10 |
| TC_ORD_12 | State - Final State | Invalid transition from final state `canceled -> confirmed` | Order (`canceled`) -> `{"status": "confirmed"}` | 400 | Rejected with `400`; `canceled` is immutable | FR-10 |
| TC_ORD_13 | State - Final State | Invalid transition from final state `canceled -> delivered` | Order (`canceled`) -> `{"status": "delivered"}` | 400 | Rejected with `400`; `canceled` cannot move to `delivered` | FR-10 |
| TC_ORD_14 | State - Self | Self-transition `pending -> pending` | Fresh order (`pending`) -> `{"status": "pending"}` | 400 | Rejected or idempotent without corrupting order (Giả định: 400) | FR-10 |
| TC_ORD_15 | State - Backward | Invalid backward transition `confirmed -> pending` | Order (`confirmed`) -> `{"status": "pending"}` | 400 | Rejected with `400`; order remains `confirmed` | FR-10 |

---

## 3. Equivalence Partitioning & Boundary Value Analysis (`TC_ORD_16` – `TC_ORD_27`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_ORD_16 | EP - Invalid Status | Out-of-enum status `"shipped"` | `PUT /api/admin/orders/{{orderId}}/status` `{"status": "shipped"}` | 400 | Rejected with `400` validation error | FR-10, FR-18 |
| TC_ORD_17 | EP - Invalid Status | Out-of-enum status `"done"` | `{"status": "done"}` | 400 | Rejected with `400` validation error | FR-10, FR-18 |
| TC_ORD_18 | EP - Case | Wrong casing `"Confirmed"` | `{"status": "Confirmed"}` | 400 | Rejected because enum values are lowercase | FR-10 |
| TC_ORD_19 | EP - Invalid Status | Empty string status `""` | `{"status": ""}` | 400 | Rejected with `400` validation error | FR-18 |
| TC_ORD_20 | EP - Invalid Status | `null` status value | `{"status": null}` | 400 | Rejected with `400` validation error | FR-18 |
| TC_ORD_21 | EP - Type | Numeric status `1` | `{"status": 1}` | 400 | Rejected with `400` validation error | FR-18 |
| TC_ORD_22 | EP - Type | Array status `["confirmed"]` | `{"status": ["confirmed"]}` | 400 | Rejected cleanly with `400` | FR-18 |
| TC_ORD_23 | EP - Missing | Empty JSON body `{}` | `{}` | 400 | Rejected with `400` validation error | FR-18 |
| TC_ORD_24 | BVA - Invalid ID | Non-existent order ID `999999` | `PUT /api/admin/orders/999999/status` `{"status": "confirmed"}` | 404 | Returns `404` Not Found (Giả định: 404) | FR-18 |
| TC_ORD_25 | BVA - Invalid ID | Boundary order ID `0` | `PUT /api/admin/orders/0/status` | 404 | Rejected cleanly with `400` or `404` | FR-18 |
| TC_ORD_26 | BVA - Invalid ID | Negative order ID `-1` | `PUT /api/admin/orders/-1/status` | 400 | Rejected cleanly with `400` or `404` | FR-18 |
| TC_ORD_27 | EP - Type | Non-numeric order ID `abc` | `PUT /api/admin/orders/abc/status` | 400 | Rejected cleanly with `400` or `404`, no 500 | FR-18 |

---

## 4. Security & Method Checks (`TC_ORD_28` – `TC_ORD_34`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_ORD_28 | Security - Auth | Missing `Authorization` header | `PUT /api/admin/orders/{{orderId}}/status` without token | 401 | Rejected with `401 Unauthorized` | SEC-02 |
| TC_ORD_29 | Security - Auth | Invalid JWT token | `Authorization: Bearer invalid.token.here` | 401 | Rejected with `401` or `403` | SEC-02 |
| TC_ORD_30 | Security - RBAC | Normal user attempts to update order status | `Authorization: Bearer {{userToken}}` -> `PUT /api/admin/orders/{{orderId}}/status` | 403 | Must return `403 Forbidden`; order status unchanged | FR-12, SEC-03 |
| TC_ORD_31 | Security - SQLi | SQLi payload in `:id` (`1 OR 1=1`) | `PUT /api/admin/orders/1%20OR%201%3D1/status` | 400 | Parameterized query blocks SQLi; no mass update | SEC-05 |
| TC_ORD_32 | Security - SQLi | SQLi payload in `status` (`confirmed'; DROP TABLE orders;--`) | `{"status": "confirmed'; DROP TABLE orders;--"}` | 400 | Rejected cleanly; `orders` table intact | SEC-05 |
| TC_ORD_33 | Security - Method | Unsupported `DELETE /api/admin/orders/1/status` | `DELETE /api/admin/orders/1/status` | 404 | Rejected with `404` or `405` | FR-18 |
| TC_ORD_34 | Security - Method | Unsupported `POST /api/admin/orders/1/status` | `POST /api/admin/orders/1/status` | 404 | Rejected with `404` or `405` | FR-18 |

---

## 5. Schema & Contract Validation (`TC_ORD_35` – `TC_ORD_38`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_ORD_35 | Schema - Headers | Verify HTTP 200 and JSON Content-Type on valid update | Valid `PUT /api/admin/orders/{{orderId}}/status` | 200 | `Content-Type` includes `application/json` | FR-18 |
| TC_ORD_36 | Schema - Oracle | Verify `GET /api/admin/orders` order object schema | `GET /api/admin/orders` | 200 | Array of orders with `id`, `user_id`, `total_amount`, `shipping_address`, `status`, `created_at` | FR-18 |
| TC_ORD_37 | Schema - Error | Verify 400 error JSON format on invalid transition/status | `PUT /api/admin/orders/{{orderId}}/status` `{"status": "invalid"}` | 400 | Error JSON contains `message`/`error`, no SQLite stack trace | FR-10, FR-18 |
| TC_ORD_38 | Schema - Error | Verify 403 error JSON format for normal user | Normal user calling admin status endpoint | 403 | Error JSON contains clear authorization error message | SEC-03 |
