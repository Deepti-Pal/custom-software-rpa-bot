# Architecture & Design Notes

## Data Flow
1. **Ingest:** `records_sample.xlsx` (columns: `Name`, `Email`, `Phone`, `City`, `Status`).
2. **Pre-flight (Optional / CI):** `src/validate_records.py` checks required fields, regex constraints, and emits a machine-readable report.
3. **Execution (PAD):** Launches Excel, reads rows with headers, opens `src/web_form.html` in Edge, submits each row via DOM script inside an error-handling block, writes `Status` back to Column E, and saves.

## Failure Modes & Mitigations
- **Invalid customer data:** Captured as `FAILED: <reason>` in Column E; batch continues.
- **Browser/DOM exception:** Caught by error block; marked `FAILED: automation error` and logged.
- **File lock on Excel:** Close Excel prior to run; future enhancement is copying to a working file and promoting on success.

## Desktop Flow vs. Cloud Flow
- **Desktop flow:** Best for local files, legacy apps, and UI/DOM automation on a Windows runner.
- **Cloud flow:** Best for API/webhook triggers, approvals, and SaaS connectors; often orchestrates unattended desktop flows in production.
