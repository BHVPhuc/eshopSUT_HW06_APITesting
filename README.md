# HW06 — API Testing & AI-Assisted Test Generation (EShop SUT)

- **Student:** Phúc (`23120328`)
- **Course:** Software Testing — HW06-AI
- **SUT:** EShop (`http://localhost:3000`)

## Assigned APIs (Phúc)
1. **Pool A — `GET /api/products/:id`** *(FR-06: Product Detail View)*
2. **Pool B — `POST /api/checkout`** *(FR-08: Checkout — oracles: `GET /api/orders/my-orders`, `GET /api/orders/:id`, `GET /api/cart`)*
3. **Pool C — `PUT /api/admin/orders/:id/status`** *(FR-18 + FR-10: Order Management / Order State Machine — oracle: `GET /api/admin/orders`)*

## Workspace Structure
```text
HW06/
├── .github/workflows/   # CI/CD GitHub Actions (SUT + Newman)
├── agent-skill/         # Self-drawn architecture diagram + pseudocode
├── postman/             # Postman Collection, Environment, Data files (CSV)
├── reports/             # Main Report, AI Audit Report, Bug Report, CICD Report, Newman HTML
├── screenshots/         # Postman Console (X-Student-Id), CI runs, GitHub Issues
├── test-cases/          # Step 1 Raw, Step 2 Audit + Excel, Step 3 Extended
├── package.json         # Local Newman + newman-reporter-htmlextra
└── README.md            # Overview, Self-Assessment Table & Test Summary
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

## Test Summary (Pending Step 4 Execution)
| API Endpoint | AI Generated | Audit: VALID | Audit: INVALID | Audit: INCOMPLETE | Extended |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `GET /api/products/:id` | 0 | 0 | 0 | 0 | 0 |
| `POST /api/checkout` | 0 | 0 | 0 | 0 | 0 |
| `PUT /api/admin/orders/:id/status` | 0 | 0 | 0 | 0 | 0 |
