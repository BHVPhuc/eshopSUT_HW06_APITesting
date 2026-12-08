# Step 1 (AI Generated Raw Test Cases) — API 2: `POST /api/checkout`

- **Endpoint:** `POST /api/checkout`
- **Requirement:** FR-08 (Checkout), FR-10 (Initial `pending` state), SEC-02, SEC-04, SEC-05
- **Authentication:** Required (`Authorization: Bearer <userToken>`)
- **Generated Count:** 38 test cases (`TC_CHK_01` – `TC_CHK_38`)

---

## 1. Spec & Parameter Summary
- **Method & Path:** `POST /api/checkout`
- **Headers:** `Authorization: Bearer <userToken>`, `Content-Type: application/json`
- **Request Body:**
  ```json
  {
    "total_amount": 200000,
    "shipping_address": "123 Le Loi, TP.HCM"
  }
  ```
- **Oracles:** Verify created order via `GET /api/orders/my-orders` / `GET /api/orders/:id` and verify cart cleared via `GET /api/cart`.

---

## 2. Equivalence Partitioning & Boundary Value Analysis (`TC_CHK_01` – `TC_CHK_22`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_CHK_01 | EP - Valid | Checkout with 1 item in cart and matching `total_amount` | Add 1 item -> `POST /api/checkout` (`total_amount` matches cart, valid `shipping_address`) | 200 | Order created (`200`/`201`) with `status: "pending"` | FR-08, FR-10 |
| TC_CHK_02 | EP - Valid | Checkout with multiple items in cart | Add 2 distinct items -> `POST /api/checkout` | 200 | Order created with sum of all cart items | FR-08 |
| TC_CHK_03 | EP - Invalid | Checkout with empty cart | Ensure cart is empty -> `POST /api/checkout` | 400 | Rejected with `400` (cannot checkout empty cart; Giả định: 400) | FR-08 |
| TC_CHK_04 | BVA - Invalid | `total_amount` equals `0` | `{"total_amount": 0, "shipping_address": "123 Le Loi"}` | 400 | Rejected or server recalculates from cart; order never stored with 0 total | FR-08 |
| TC_CHK_05 | BVA - Invalid | Negative `total_amount` (`-50000`) | `{"total_amount": -50000, "shipping_address": "123 Le Loi"}` | 400 | Rejected or server recalculates from cart; order never stored negative | FR-08 |
| TC_CHK_06 | EP - Tampering | Tampered low `total_amount` (`1`) | `{"total_amount": 1, "shipping_address": "123 Le Loi"}` | 200 | Backend recalculates real total from cart, ignoring client `total_amount: 1` | FR-08 |
| TC_CHK_07 | EP - Type | Non-numeric string `total_amount` (`"abc"`) | `{"total_amount": "abc", "shipping_address": "123 Le Loi"}` | 400 | Rejected or recalculated cleanly without `NaN` stored | FR-08 |
| TC_CHK_08 | EP - Invalid | `total_amount` is `null` | `{"total_amount": null, "shipping_address": "123 Le Loi"}` | 400 | Rejected or recalculated cleanly from cart | FR-08 |
| TC_CHK_09 | EP - Missing | Missing `total_amount` key | `{"shipping_address": "123 Le Loi"}` | 200 | Backend calculates from cart or rejects cleanly if required | FR-08 |
| TC_CHK_10 | BVA - Invalid | Empty `shipping_address` (`""`) | `{"total_amount": 100000, "shipping_address": ""}` | 400 | Rejected with `400` validation error (Giả định: 400) | FR-08 |
| TC_CHK_11 | BVA - Invalid | Whitespace-only `shipping_address` (`"   "`) | `{"total_amount": 100000, "shipping_address": "   "}` | 400 | Rejected with `400` validation error (Giả định: 400) | FR-08 |
| TC_CHK_12 | BVA - Length | Very long `shipping_address` (500+ chars) | `{"total_amount": 100000, "shipping_address": "<520 chars>"}` | 200 | Accepted or bounded cleanly with `400` without DB crash | FR-08 |
| TC_CHK_13 | EP - Valid | Vietnamese UTF-8 characters in `shipping_address` | `{"total_amount": 100000, "shipping_address": "227 Nguyễn Văn Cừ, Q.5, TP.HCM"}` | 200 | Stored cleanly with intact UTF-8 characters | FR-08 |
| TC_CHK_14 | EP - Missing | Missing `shipping_address` key | `{"total_amount": 100000}` | 400 | Rejected with `400` validation error (Giả định: 400) | FR-08 |
| TC_CHK_15 | EP - Invalid | Non-string numeric `shipping_address` (`12345`) | `{"total_amount": 100000, "shipping_address": 12345}` | 400 | Rejected for invalid type (Giả định: 400) | FR-08 |
| TC_CHK_16 | EP - Empty | Empty JSON body `{}` | `{}` | 400 | Rejected with `400` validation error (Giả định: 400) | FR-08 |
| TC_CHK_17 | EP - Malformed | JSON array body `[]` instead of object | `[]` | 400 | Rejected cleanly without 500 unhandled exception | FR-08 |
| TC_CHK_18 | EP - Extra | Extra unexpected field `discount_code` in body | `{"total_amount": 100000, "shipping_address": "123 Le Loi", "discount": 99999}` | 200 | Extra field ignored; total matches cart | FR-08 |
| TC_CHK_19 | BVA - Upper | Very large `total_amount` (`999999999999`) | `{"total_amount": 999999999999, "shipping_address": "123 Le Loi"}` | 200 | Backend recalculates from cart rather than trusting huge client total | FR-08 |
| TC_CHK_20 | EP - Type | Boolean `shipping_address` (`true`) | `{"total_amount": 100000, "shipping_address": true}` | 400 | Rejected with `400` validation error | FR-08 |
| TC_CHK_21 | EP - Invalid | `shipping_address` is `null` | `{"total_amount": 100000, "shipping_address": null}` | 400 | Rejected with `400` validation error | FR-08 |
| TC_CHK_22 | EP - Method | Wrong HTTP GET on `/api/checkout` | `GET /api/checkout` | 404 | Rejected with `404` or `405` | FR-08 |

---

## 3. State Transition Testing (`TC_CHK_23` – `TC_CHK_27`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_CHK_23 | State - Initial | New order starts in `pending` state | Valid `POST /api/checkout` -> check order | 200 | Created order has `status === "pending"` | FR-08, FR-10 |
| TC_CHK_24 | State - Cart Clear | Cart becomes empty after successful checkout | `POST /api/checkout` -> `GET /api/cart` | 200 | `GET /api/cart` returns empty array `[]` | FR-08 |
| TC_CHK_25 | State - Double Checkout | Immediate second checkout fails after cart cleared | Valid checkout -> immediate 2nd `POST /api/checkout` | 400 | Second checkout rejected because cart is now empty | FR-08 |
| TC_CHK_26 | State - History | Created order appears in user's order history | `POST /api/checkout` -> `GET /api/orders/my-orders` | 200 | Order ID appears in user's `my-orders` list | FR-08, FR-11 |
| TC_CHK_27 | State - Re-add | User can add new items and checkout again after clearing | Checkout -> add new item -> checkout again | 200 | Second order created cleanly with new order ID | FR-08 |

---

## 4. Security Testing (`TC_CHK_28` – `TC_CHK_33`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_CHK_28 | Security - Auth | Missing `Authorization` header | `POST /api/checkout` without token | 401 | Rejected with `401 Unauthorized` | SEC-02 |
| TC_CHK_29 | Security - Auth | Invalid JWT string | `Authorization: Bearer invalid.token.123` | 401 | Rejected with `401` or `403` | SEC-02 |
| TC_CHK_30 | Security - Auth | Malformed header without `Bearer` prefix | `Authorization: {{userToken}}` | 401 | Rejected with `401` | SEC-02 |
| TC_CHK_31 | Security - Auth | Tampered JWT signature | Valid token with modified signature char | 401 | Rejected with `401`/`403` | SEC-02 |
| TC_CHK_32 | Security - XSS | XSS payload `<img src=x onerror=alert(1)>` in `shipping_address` | `{"total_amount": 100000, "shipping_address": "<img src=x onerror=alert(1)>"}` | 200 | Stored safely in parameterized query; UI must escape on render | SEC-04 |
| TC_CHK_33 | Security - SQLi | SQLi payload `'); DROP TABLE orders;--` in `shipping_address` | `{"total_amount": 100000, "shipping_address": "123'); DROP TABLE orders;--"}` | 200 | Parameterized query keeps `orders` table intact; no 500 error | SEC-05 |

---

## 5. Schema & Contract Validation (`TC_CHK_34` – `TC_CHK_38`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_CHK_34 | Schema - Headers | Verify HTTP 200/201 and `application/json` Content-Type | Valid `POST /api/checkout` | 200 | Status `200` or `201`; `Content-Type` includes `application/json` | FR-08 |
| TC_CHK_35 | Schema - Response | Verify response returns created order ID | Valid `POST /api/checkout` | 200 | JSON body contains numeric order ID (`orderId` or `id`) | FR-08 |
| TC_CHK_36 | Schema - Oracle | Verify `GET /api/orders/my-orders` order schema | `GET /api/orders/my-orders` after checkout | 200 | Order object has `id`, `total_amount`, `shipping_address`, `status`, `created_at` | FR-08, FR-11 |
| TC_CHK_37 | Schema - Error | Verify `400` error JSON format on empty cart | `POST /api/checkout` with empty cart | 400 | Error JSON contains `message`/`error` string, no stack trace | FR-08 |
| TC_CHK_38 | Schema - Error | Verify `401` error JSON format when unauthenticated | `POST /api/checkout` without token | 401 | Error JSON contains auth error message, no internal info | SEC-02 |
