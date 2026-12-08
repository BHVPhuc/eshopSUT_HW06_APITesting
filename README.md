# HW06 — API Testing & AI-Assisted Test Generation (EShop SUT)

- **Student:** Phúc (`23120328`)
- **Course:** Software Testing — HW06-AI
- **SUT:** EShop (`http://localhost:3000`)
- **Public GitHub Repo:** https://github.com/BHVPhuc/eshopSUT_HW06_APITesting

## Assigned APIs (Phúc)
1. **Pool A — `GET /api/products/:id`** *(FR-06: Product Detail View)*
2. **Pool B — `POST /api/checkout`** *(FR-08: Checkout — oracles: `GET /api/orders/my-orders`, `GET /api/orders/:id`, `GET /api/cart`)*
3. **Pool C — `PUT /api/admin/orders/:id/status`** *(FR-18 + FR-10: Order Management / Order State Machine — oracle: `GET /api/admin/orders`)*

## Workspace Structure
```text
HW06/
├── .github/workflows/api-tests.yml   # CI/CD GitHub Actions (SUT + Newman)
├── agent-skill/                      # AI-Driven Test Generator diagram (PNG) & pseudocode.py
├── postman/                          # Collection JSON, Environment JSON, Data CSVs
├── reports/                          # Main Report, AI Audit Report, Bug Report, CICD Report, Newman HTML
├── screenshots/                      # Postman Console (X-Student-Id), CI runs, GitHub Issues
├── test-cases/                       # Step 1 Raw, Step 2 Audit + Excel, Step 3 Extended
├── git_commit_log.txt                # Exported git commit history
├── package.json                      # Local Newman + newman-reporter-htmlextra
└── README.md                         # Overview, Self-Assessment Table & Test Summary
```

## Setup & Local Execution
1. Start (or restart to reset SQLite + RAM cart) the SUT backend in `../eshop-sut/backend`:
   ```bash
   node server.js
   ```
2. Run Newman tests:
   ```bash
   npm run test:api
   ```

## Test Design & Newman Execution Summary

- **APIs tested:** `3` (`GET /api/products/:id`, `POST /api/checkout`, `PUT /api/admin/orders/:id/status`)
- **Test cases designed:** `132` (`114` AI generated + `18` Extend) → **`128` active planned cases** after excluding `4 INVALID` (`TC_PDET_30`, `TC_PDET_32`, `TC_CHK_32`, `TC_ORD_33`), matching `HW06_TestCases_Audited_23120328.xlsx`.
- **Execution reconciliation (see [Test_Traceability_Matrix.md](reports/Test_Traceability_Matrix.md)) — 100% (`128/128`) active cases executed (`0` Design-Only):**
  - **Main Collection (`newman-report.html`):** `125` design cases covered/merged (`73` PASS / `52` FAIL) across `128` requests (`152` HTTP execs, `129` assertions: `85` passed, `44` failed).
  - **CSV Data-Driven Runs (`newman -d`):** `38` CSV rows across 3 files (`7` + `6` + `25`), including all **25/25** `5 × 5` state transitions for API 3 with stored status checked before and after each transition (**24 cases passed, 1 failed**, **73/75 assertions passed**) and adding `3` unique cases (`TC_PDET_EXT_06`, `TC_CHK_04`, `TC_ORD_09`) — reports: [newman-dd-api1.html](reports/newman-dd-api1.html), [newman-dd-api2.html](reports/newman-dd-api2.html), [newman-dd-api3.html](reports/newman-dd-api3.html).
- **Genuine bugs reproduced & reported:** `8` (`BUG-01` – `BUG-08`; personal repo Issues `#1`–`#8`, shared SUT repo `kqanGit/eshop-sut` Issues `#202`–`#209`)

### Design & Audit Summary (132 Designed → 128 Active Audited Cases)
| API Endpoint | AI Generated | Audit: VALID | Audit: INVALID (Excluded) | Audit: INCOMPLETE | Extended (Step 3) | Active Planned (Excel) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `GET /api/products/:id` | 38 | 33 | 2 | 3 | 6 | **42** |
| `POST /api/checkout` | 38 | 30 | 1 | 7 | 6 | **43** |
| `PUT /api/admin/orders/:id/status` | 38 | 31 | 1 | 6 | 6 | **43** |
| **Total** | **114** | **94** | **4** | **16** | **18** | **128** |

### Newman Execution Summary (`http://localhost:3000`)
| Collection Folder | Collection Requests (HTTP Execs) | Failed Assertions (SUT Bugs) |
| :--- | :---: | :---: |
| `00 - Setup & Auth` | 3 (3) | 0 |
| `01 - API 1: GET /api/products/:id (FR-06)` | 31 (38) | 22 |
| `02 - API 2: POST /api/checkout (FR-08)` | 42 (52) | 17 |
| `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10)` | 52 (59) | 5 |
| **Newman Official Totals (`run.stats`)** | **152 requests** | **44 failed / 129 total (85 passed)** |

## Self-Assessment Table

### Assessment Template (Section 15)
| No. | Criteria | Grade | Self-Assessed Grade |
| :---: | :--- | :---: | :---: |
| 1 | API 1 — full pipeline (generate + audit + extend + execute + bugs) | 30 | 27 |
| 2 | API 2 — full pipeline (same criteria) | 30 | 28 |
| 3 | API 3 — full pipeline (same criteria) | 30 | 28 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 8 |
| | **Total** | **100** | **91** |

### Deliverables Checklist
| Deliverable | Status | Notes / Evidence |
| :--- | :---: | :--- |
| Main Report (MD + PDF) | Done | [reports/Main_Report.md](reports/Main_Report.md), [reports/Main_Report.pdf](reports/Main_Report.pdf) |
| Public GitHub Repo + Commit Log | Done | https://github.com/BHVPhuc/eshopSUT_HW06_APITesting · [git_commit_log.txt](git_commit_log.txt) |
| Postman Collection + Newman HTML + `X-Student-Id` Screenshot | Done | [eshop_hw06.postman_collection.json](postman/eshop_hw06.postman_collection.json), [eshop_hw06_data_driven.postman_collection.json](postman/eshop_hw06_data_driven.postman_collection.json), [newman-report.html](reports/newman-report.html), [newman-dd-api1..3.html](reports/newman-dd-api1.html), [Test_Traceability_Matrix.md](reports/Test_Traceability_Matrix.md), [postman_console_x_student_id.png](screenshots/postman_console_x_student_id.png) |
| CI/CD Report (1 Pass + 1 Fail commit, all 3 APIs) | Done | [.github/workflows/api-tests.yml](.github/workflows/api-tests.yml), [eshop_hw06_ci_regression.postman_collection.json](postman/eshop_hw06_ci_regression.postman_collection.json), [reports/CICD_Report.md](reports/CICD_Report.md), [ci_pass_commit.png](screenshots/ci_pass_commit.png), [ci_fail_commit.png](screenshots/ci_fail_commit.png) |
| Excel Test Cases & Test Summary | Done | [test-cases/HW06_TestCases_Audited_23120328.xlsx](test-cases/HW06_TestCases_Audited_23120328.xlsx) |
| AI Test-Generator Diagram (self-drawn) + Pseudocode | Done | [agent-skill/architecture_diagram.png](agent-skill/architecture_diagram.png), [agent-skill/pseudocode.py](agent-skill/pseudocode.py) |
| Bug Report + GitHub Issues Screenshots | Done | [reports/Bug_Report.md](reports/Bug_Report.md), [GitHub Issues (#1–#8)](https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues) (`screenshots/issue_bug01_*.png` – `issue_bug08_*.png`) |
| AI Audit Report + AI Critique (200–300 words) | Done | [reports/AI_Audit_Report.md](reports/AI_Audit_Report.md), [reports/AI_Audit_Report.pdf](reports/AI_Audit_Report.pdf) |
