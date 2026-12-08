# CI/CD Integration Report (GitHub Actions + Newman) — Phúc (`23120328`)

## 1. Pipeline Configuration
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

> **Cần điền sau khi bạn tạo repo GitHub mới cho Phúc và push lên:**

### Sample Commit 1 — Passing Build (All executed API tests pass)
- **Mục đích:** Chứng minh workflow dựng SUT thành công và trả exit code `0` khi chạy tập test pass (ví dụ `--folder "00 - Setup & Auth"`).
- **Commit Link:** `<PASTE_GITHUB_PASSING_COMMIT_URL>`
- **GitHub Actions Run Link:** `<PASTE_GITHUB_ACTIONS_PASS_URL>`
- **Screenshot:** `../screenshots/ci_pass_commit.png`

### Sample Commit 2 — Failing Build (1+ test case fails)
- **Mục đích:** Chứng minh pipeline hoạt động như một *quality gate* thật (trả exit code khác `0` khi chạy full collection gặp 29 assertion fail từ các lỗi thật của EShop SUT).
- **Commit Link:** `<PASTE_GITHUB_FAILING_COMMIT_URL>`
- **GitHub Actions Run Link:** `<PASTE_GITHUB_ACTIONS_FAIL_URL>`
- **Screenshot:** `../screenshots/ci_fail_commit.png`
