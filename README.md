# Custom Software RPA — Invoice & Registration Automation Suite

A portfolio-ready **Microsoft Robotic Process Automation (Power Automate Desktop)** repository aligned with the **Custom Software Engineering Associate (ATCI-5988850-S2080746)** role in Noida. It demonstrates end-to-end software engineering practices around RPA: structured input schemas, deterministic validation, exception handling, audit logging, run summaries, and unit tests.

## Role Alignment
- **Target Role:** Custom Software Engineering Associate (0–2 years, Noida)
- **Core Skill:** Microsoft Robotic Process Automation (Advanced)
- **Engineering Focus:** Modularity, idempotent/safe failure handling, traceable logs, automated verification, and documentation.

## Repository Structure
- `src/flow_main.txt` — Power Automate Desktop flow definition with `On block error` handling, retry/fallback behavior, and run counters.
- `src/web_form.html` — Local HTML/JS registration & intake form with client-side validation rules.
- `src/validate_records.py` — Standalone Python validator & audit-log generator (mirrors the form rules for CI/pre-flight checks).
- `data/records_sample.xlsx` — Sample dataset (generated via `tests/generate_sample_data.py` or kept in sync with test fixtures).
- `docs/architecture.md` — System design, failure modes, and desktop vs. cloud flow trade-offs.
- `docs/interview_notes.md` — Concise talking points for technical & behavioral rounds.
- `tests/test_validation.py` — Automated unit tests for record validation and summary reporting.

## Quick Start
1. **Generate/verify sample data & run unit tests**
   ```bash
   python tests/generate_sample_data.py
   pytest -q
   ```
2. **Pre-flight validate records before launching Edge**
   ```bash
   python src/validate_records.py --input data/records_sample.xlsx --out logs/preflight_report.json
   ```
3. **Run in Power Automate Desktop**
   - Place `src/web_form.html` and `data/records_sample.xlsx` in `C:\rpa-bot\` (or update paths in `src/flow_main.txt`).
   - Enable **Allow access to file URLs** on the Power Automate Edge extension (`edge://extensions` -> Details).
   - Create a desktop flow (Sequence mode, Power Fx OFF), paste `src/flow_main.txt` into **Main**, save, and run.

## Engineering Improvements Implemented
- **Pre-flight validation & JSON/CSV reporting** outside the browser to catch schema drift early.
- **Per-row error isolation** in the PAD flow so one malformed row never aborts the batch.
- **Automated tests** (`pytest`) so validation logic is verifiable without manual clicking.
