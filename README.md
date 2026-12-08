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
- **Test cases generated (AI):** `114` (`94 VALID`, `4 INVALID`, `16 INCOMPLETE`)
- **Test cases added (Extend):** `18` (`6` per API) — **Total planned:** `132`
- **Executed (Newman on `http://localhost:3000`):** `97` HTTP requests, `90` assertions (`61` passed, `29` failed)
- **Genuine bugs reproduced & reported:** `8` (`BUG-01` – `BUG-08`; personal repo Issues `#1`–`#8`, shared SUT repo `kqanGit/eshop-sut` Issues `#202`–`#209`)

### Design & Audit Summary (132 Planned Cases)
| API Endpoint | AI Generated | Audit: VALID | Audit: INVALID | Audit: INCOMPLETE | Extended (Step 3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `GET /api/products/:id` | 38 | 33 | 2 | 3 | 6 |
| `POST /api/checkout` | 38 | 30 | 1 | 7 | 6 |
| `PUT /api/admin/orders/:id/status` | 38 | 31 | 1 | 6 | 6 |
| **Total** | **114** | **94** | **4** | **16** | **18** |

### Newman Execution Summary (`http://localhost:3000`)
| Collection Folder | Collection Requests (HTTP Execs) | Failed Assertions (SUT Bugs) |
| :--- | :---: | :---: |
| `00 - Setup & Auth` | 3 (3) | 0 |
| `01 - API 1: GET /api/products/:id (FR-06)` | 21 (26) | 15 |
| `02 - API 2: POST /api/checkout (FR-08)` | 25 (28) | 9 |
| `03 - API 3: PUT /api/admin/orders/:id/status (FR-18 + FR-10)` | 40 (40) | 5 |
| **Newman Official Totals (`run.stats`)** | **97 requests** | **29 failed / 90 total (61 passed)** |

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
| Postman Collection + Newman HTML + `X-Student-Id` Screenshot | Done | [postman/eshop_hw06.postman_collection.json](postman/eshop_hw06.postman_collection.json), [reports/newman-report.html](reports/newman-report.html), [postman_console_x_student_id.png](screenshots/postman_console_x_student_id.png) |
| CI/CD Report (1 Pass + 1 Fail commit) | Done | [.github/workflows/api-tests.yml](.github/workflows/api-tests.yml), [reports/CICD_Report.md](reports/CICD_Report.md), [ci_pass_commit.png](screenshots/ci_pass_commit.png), [ci_fail_commit.png](screenshots/ci_fail_commit.png) |
| Excel Test Cases & Test Summary | Done | [test-cases/HW06_TestCases_Audited_23120328.xlsx](test-cases/HW06_TestCases_Audited_23120328.xlsx) |
| AI Test-Generator Diagram (self-drawn) + Pseudocode | Done | [agent-skill/architecture_diagram.png](agent-skill/architecture_diagram.png), [agent-skill/pseudocode.py](agent-skill/pseudocode.py) |
| Bug Report + GitHub Issues Screenshots | Done | [reports/Bug_Report.md](reports/Bug_Report.md), [GitHub Issues (#1–#8)](https://github.com/BHVPhuc/eshopSUT_HW06_APITesting/issues) (`screenshots/issue_bug01_*.png` – `issue_bug08_*.png`) |
| AI Audit Report + AI Critique (200–300 words) | Done | [reports/AI_Audit_Report.md](reports/AI_Audit_Report.md), [reports/AI_Audit_Report.pdf](reports/AI_Audit_Report.pdf) |
