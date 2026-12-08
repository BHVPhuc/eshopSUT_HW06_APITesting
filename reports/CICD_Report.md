# CI/CD Integration Report (GitHub Actions + Newman) — Phúc (`23120328`)

## 1. Pipeline Configuration
- **Repository:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting
- **Workflow file:** [.github/workflows/api-tests.yml](../.github/workflows/api-tests.yml)
- **Trigger:** `push` / `pull_request` trên nhánh `main` hoặc `master`, và `workflow_dispatch`.
- **Chiến lược bộ test trên CI:**
  - `postman/eshop_hw06.postman_collection.json` là **bộ kiểm thử phát hiện lỗi đầy đủ** (`152` HTTP requests, `129` assertions, phát hiện `44` assertion fail ứng với `8` bug chưa vá của EShop SUT: `BUG-01` – `BUG-08`).
  - Để CI/CD hoạt động đúng vai trò *regression quality gate* trên nền EShop SUT gốc chưa sửa mã nguồn, workflow chạy toàn bộ collection [eshop_hw06_ci_regression.postman_collection.json](../postman/eshop_hw06_ci_regression.postman_collection.json) (bao phủ **cả 4 folder / cả 3 API được giao**: `00 - Setup & Auth`, `01 - API 1: GET /api/products/:id`, `02 - API 2: POST /api/checkout`, `03 - API 3: PUT /api/admin/orders/:id/status` — tổng cộng `60` HTTP executions, `53` assertions, không dùng `--folder` giới hạn).
- **Các bước thực thi tự động trong GitHub Actions:**
  1. Checkout repo HW06 của Phúc và repo SUT `kqanGit/eshop-sut`.
  2. Cài đặt Node.js 20, dependencies cho `eshop-sut/backend` và `newman` + `newman-reporter-htmlextra`.
  3. Khởi động mới `node server.js` (`http://localhost:3000`) để `initDatabase()` reset sạch SQLite và giỏ hàng RAM trước mỗi lần chạy CI.
  4. Chạy `npx newman run postman/eshop_hw06_ci_regression.postman_collection.json -e postman/eshop_local.postman_environment.json -r cli,htmlextra --reporter-htmlextra-export reports/newman-ci-report.html`.
  5. Upload artifact `reports/newman-ci-report.html` và `backend.log` (`if: always()`).

---

## 2. Hai Commit Minh Họa (1 Pass toàn bộ 3 API + 1 Fail đúng 1 test case)

### Sample Commit 1 — Passing Build (All API regression tests across all 3 APIs pass)
- **Mục đích:** Chứng minh pipeline chạy trọn vẹn **cả 3 API** (`60` HTTP requests, `53/53` assertions pass, `0` failed, exit code `0` — `Success`).
- **Commit SHA:** `973365b42e094f8dae4d192ba9c4db16088ff8db`
- **Commit Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/commit/973365b42e094f8dae4d192ba9c4db16088ff8db
- **GitHub Actions Run Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/actions/runs/47999535170
- **Screenshot:** `../screenshots/ci_pass_commit.png`

### Sample Commit 2 — Failing Build (Exactly 1 API test case fails)
- **Mục đích:** Bổ sung đúng 1 ca `TC_CI_FAIL_01` (`GET /api/products/999999` kỳ vọng `404` — `BUG-01`) vào bộ CI để chứng minh pipeline bắt được **đúng 1 test case fail** (`61` requests, `54` assertions: `53` passed, **`1` failed**, exit code `1` — `Failure`).
- **Commit SHA:** `f918e5e683fabfcc6c9190d5fb9fe1937220c84b`
- **Commit Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/commit/f918e5e683fabfcc6c9190d5fb9fe1937220c84b
- **GitHub Actions Run Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/actions/runs/47999331136
- **Screenshot:** `../screenshots/ci_fail_commit.png`
