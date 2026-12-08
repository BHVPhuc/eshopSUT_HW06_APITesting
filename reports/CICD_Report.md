# CI/CD Integration Report (GitHub Actions + Newman) — Phúc (`23120328`)

## 1. Pipeline Configuration
- **Repository:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting
- **Workflow file:** [.github/workflows/api-tests.yml](../.github/workflows/api-tests.yml)
- **Trigger:** `push` / `pull_request` trên nhánh `main` hoặc `master`, và `workflow_dispatch`.
- **Các bước thực thi tự động:**
  1. Checkout repo HW06 của Phúc và repo SUT `kqanGit/eshop-sut`.
  2. Cài đặt Node.js 20, dependencies cho `eshop-sut/backend` và `newman` + `newman-reporter-htmlextra`.
  3. Khởi động mới `node server.js` (`http://localhost:3000`) để `initDatabase()` reset sạch SQLite và giỏ hàng RAM trước mỗi lần chạy CI.
  4. Chạy `npx newman run postman/eshop_hw06.postman_collection.json -e postman/eshop_local.postman_environment.json -r cli,htmlextra`.
  5. Upload artifact `reports/newman-ci-report.html` và `backend.log` (`if: always()`).

---

## 2. Hai Commit Minh Họa (1 Pass + 1 Fail)

### Sample Commit 1 — Passing Build (All executed API tests pass)
- **Mục đích:** Chứng minh workflow dựng SUT thành công và trả exit code `0` (`success`) khi chạy smoke suite `--folder "00 - Setup & Auth"` (`3` requests, `3` assertions pass).
- **Commit SHA:** `e0d21ce75feeb66b0e80a3f3de52f07aadd4959c`
- **Commit Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/commit/e0d21ce75feeb66b0e80a3f3de52f07aadd4959c
- **GitHub Actions Run Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/actions/runs/47988301637
- **Screenshot:** `../screenshots/ci_pass_commit.png` *(chụp trang Actions run xanh để gắn kèm)*

### Sample Commit 2 — Failing Build (1+ test case fails)
- **Mục đích:** Chứng minh pipeline hoạt động như một *quality gate* thật (`failure`, exit code `1`) khi chạy full collection gặp **29 assertion fail** bắt trúng 8 lỗi thật của EShop SUT (`BUG-01` – `BUG-08`).
- **Commit SHA:** `eda64a215f5c3b0f910b3c56609d071d42d4f469`
- **Commit Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/commit/eda64a215f5c3b0f910b3c56609d071d42d4f469
- **GitHub Actions Run Link:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/actions/runs/47987969705
- **Screenshot:** `../screenshots/ci_fail_commit.png` *(chụp trang Actions run đỏ để gắn kèm)*
