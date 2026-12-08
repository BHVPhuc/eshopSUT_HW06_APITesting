# Step 1 (AI Generated Raw Test Cases) — API 1: `GET /api/products/:id`

- **Endpoint:** `GET /api/products/:id`
- **Requirement:** FR-06 (Product Detail View), SEC-05
- **Authentication:** None (Public)
- **Generated Count:** 38 test cases (`TC_PDET_01` – `TC_PDET_38`)

---

## 1. Spec & Parameter Summary
- **Method & Path:** `GET /api/products/:id`
- **Path Parameter:** `:id` (integer product ID)
- **Expected Success Payload:** Single JSON object containing `id`, `name`, `price`, `description`, `imageUrl`, `category_id`.
- **State Transitions:** N/A for this endpoint (read-only stateless detail lookup).

---

## 2. Equivalence Partitioning & Boundary Value Analysis (`TC_PDET_01` – `TC_PDET_22`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_PDET_01 | EP - Valid | Fetch existing product ID 1 | `GET /api/products/1` | 200 | Returns single JSON object for product `id: 1` | FR-06 |
| TC_PDET_02 | EP - Valid | Fetch existing product ID 2 | `GET /api/products/2` | 200 | Returns single JSON object for product `id: 2` | FR-06 |
| TC_PDET_03 | BVA - Valid | Fetch maximum existing seeded product ID | `GET /api/products/{{maxProdId}}` | 200 | Returns single JSON object matching highest seeded ID | FR-06 |
| TC_PDET_04 | BVA - Invalid | Fetch boundary ID `max + 1` (first non-existent positive ID) | `GET /api/products/{{maxPlusOneId}}` | 404 | Returns `404` with error message (Giả định: 404) | FR-06 |
| TC_PDET_05 | BVA - Invalid | Non-existent large ID `999999` | `GET /api/products/999999` | 404 | Returns `404` not found JSON error (Giả định: 404) | FR-06 |
| TC_PDET_06 | BVA - Invalid | Boundary ID `0` | `GET /api/products/0` | 404 | Rejected cleanly with `400` or `404` (Giả định: 404) | FR-06 |
| TC_PDET_07 | BVA - Invalid | Negative boundary ID `-1` | `GET /api/products/-1` | 400 | Rejected cleanly with `400` or `404` (Giả định: 400/404) | FR-06 |
| TC_PDET_08 | EP - Type | Decimal ID `1.5` | `GET /api/products/1.5` | 400 | Rejected because ID must be integer | FR-06 |
| TC_PDET_09 | EP - Type | Alphabetic ID `abc` | `GET /api/products/abc` | 400 | Rejected cleanly without 500 error | FR-06 |
| TC_PDET_10 | EP - Type | Boolean literal `true` as ID | `GET /api/products/true` | 400 | Rejected cleanly with `400` or `404` | FR-06 |
| TC_PDET_11 | EP - Edge | Leading zero numeric ID `01` | `GET /api/products/01` | 200 | Either returns product 1 or rejects `400`/`404` cleanly | FR-06 |
| TC_PDET_12 | EP - Edge | URL-encoded space `%20` as ID | `GET /api/products/%20` | 400 | Rejected with `400` or `404`, no 500 error | FR-06 |
| TC_PDET_13 | EP - Edge | URL-encoded single quote `%27` as ID | `GET /api/products/%27` | 400 | Handled safely without SQL syntax error | SEC-05 |
| TC_PDET_14 | BVA - Upper | Very large 14-digit integer `99999999999999` | `GET /api/products/99999999999999` | 404 | Returns `404` without overflow crash | FR-06 |
| TC_PDET_15 | BVA - Upper | Beyond JS `MAX_SAFE_INTEGER` (`9007199254740993`) | `GET /api/products/9007199254740993` | 404 | Returns `404` cleanly without crash | FR-06 |
| TC_PDET_16 | EP - Missing | Empty ID (`/api/products/`) hits list route | `GET /api/products/` | 200 | Routes to product listing (returns JSON array, not single object) | FR-05, FR-06 |
| TC_PDET_17 | EP - Special | Special characters `@#$` in ID | `GET /api/products/%40%23%24` | 400 | Rejected with `400` or `404` JSON error | FR-06 |
| TC_PDET_18 | EP - Edge | Literal string `null` as ID | `GET /api/products/null` | 400 | Rejected cleanly with `400` or `404` | FR-06 |
| TC_PDET_19 | EP - Edge | Literal string `undefined` as ID | `GET /api/products/undefined` | 400 | Rejected cleanly with `400` or `404` | FR-06 |
| TC_PDET_20 | EP - Edge | Negative decimal `-1.5` as ID | `GET /api/products/-1.5` | 400 | Rejected cleanly with `400` or `404` | FR-06 |
| TC_PDET_21 | BVA - Length | Very long string ID (255 characters) | `GET /api/products/<255 'a' chars>` | 400 | Rejected cleanly with `400` or `404`, no 500 error | FR-06 |
| TC_PDET_22 | EP - Edge | Extra unexpected query parameter with valid ID | `GET /api/products/1?extra=123` | 200 | Returns product 1 normally, ignoring unknown query param | FR-06 |

---

## 3. State Transition & Consistency (`TC_PDET_23` – `TC_PDET_24`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_PDET_23 | State - Consistency | Newly added product is immediately retrievable by ID | Admin `POST /api/products` -> `GET /api/products/{{newId}}` | 200 | Returns newly created product details matching submitted values | FR-06, FR-15 |
| TC_PDET_24 | State - Consistency | Deleted product is no longer retrievable by ID | Admin `DELETE /api/products/{{newId}}` -> `GET /api/products/{{newId}}` | 404 | Returns `404` Not Found after product deletion | FR-06, FR-15 |

---

## 4. Security & HTTP Method Checks (`TC_PDET_25` – `TC_PDET_32`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_PDET_25 | Security - SQLi | Boolean SQL injection `1 OR 1=1` in `:id` | `GET /api/products/1%20OR%201%3D1` | 400 | Parameterized query blocks SQLi; returns `400`/`404`, not product dump | SEC-05 |
| TC_PDET_26 | Security - SQLi | Quoted boolean SQLi `1' OR '1'='1` in `:id` | `GET /api/products/1%27%20OR%20%271%27%3D%271` | 400 | Does not cause 500 SQL syntax error or return unintended data | SEC-05 |
| TC_PDET_27 | Security - SQLi | Stacked query `1; DROP TABLE products--` in `:id` | `GET /api/products/1%3B%20DROP%20TABLE%20products--` | 400 | Products table remains intact; no DB error leaked | SEC-05 |
| TC_PDET_28 | Security - SQLi | UNION SELECT payload in `:id` | `GET /api/products/-1%20UNION%20SELECT%201,2,3,4,5,6--` | 400 | Does not inject fake product row; returns `400`/`404` | SEC-05 |
| TC_PDET_29 | Security - Traversal | Path traversal `../` targeting admin endpoint | `GET /api/products/..%2F..%2Fapi%2Fadmin%2Fusers` | 404 | Rejected cleanly with `400`/`404`; never routes to admin data | SEC-05 |
| TC_PDET_30 | Security - XSS | XSS payload in `:id` parameter | `GET /api/products/%3Cscript%3Ealert(1)%3C%2Fscript%3E` | 400 | Returns JSON error safely without HTML execution | SEC-04 |
| TC_PDET_31 | Security - Method | Unsupported `PATCH /api/products/1` | `PATCH /api/products/1` | 404 | Rejected with `404` or `405` without modifying product | FR-06 |
| TC_PDET_32 | Security - Auth | Unauthorized `DELETE /api/products/1` without token | `DELETE /api/products/1` | 401 | Protected mutation rejected with `401` | SEC-02 |

---

## 5. Schema & Contract Validation (`TC_PDET_33` – `TC_PDET_38`)

| ID | Category | Test Case Name | Input / Request | Expected Status | Expected Behavior / Assertions | Spec Ref |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| TC_PDET_33 | Schema - Headers | Verify HTTP 200 and `application/json` Content-Type | `GET /api/products/1` | 200 | `Content-Type` header includes `application/json` | FR-06 |
| TC_PDET_34 | Schema - Root Type | Verify response body is a single JSON object (not array) | `GET /api/products/1` | 200 | Body is `object` and `!Array.isArray(body)` | FR-06 |
| TC_PDET_35 | Schema - Fields | Verify object contains required product fields | `GET /api/products/1` | 200 | Contains `id`, `name`, `price`, `description`, `imageUrl`, `category_id` | FR-06 |
| TC_PDET_36 | Schema - Types | Verify `price` is a positive number (> 0) | `GET /api/products/1` | 200 | `typeof price === 'number' && price > 0` | FR-06, FR-15 |
| TC_PDET_37 | Schema - Types | Verify `id` and `category_id` are integers | `GET /api/products/1` | 200 | `Number.isInteger(id)` and `Number.isInteger(category_id)` | FR-06 |
| TC_PDET_38 | Schema - Error | Verify 404 error response JSON structure & no stack trace | `GET /api/products/999999` | 404 | Error JSON contains `message`/`error`, no SQLite stack trace | FR-06 |
