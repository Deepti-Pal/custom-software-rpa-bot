import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^\d{10}$")


def validate_record(row: Dict[str, Any]) -> str:
    name = str(row.get("Name") or "").strip()
    email = str(row.get("Email") or "").strip()
    phone = str(row.get("Phone") or "").strip()
    city = str(row.get("City") or "").strip()

    if not name:
        return "FAILED: name missing"
    if not EMAIL_RE.match(email):
        return "FAILED: invalid email"
    if not PHONE_RE.match(phone):
        return "FAILED: phone must be 10 digits"
    if not city:
        return "FAILED: city missing"
    return "SUCCESS"


def validate_rows(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    results = []
    success = 0
    failed = 0
    for idx, row in enumerate(rows, start=2):
        status = validate_record(row)
        if status == "SUCCESS":
            success += 1
        else:
            failed += 1
        results.append({"row": idx, "status": status})
    return {
        "total": len(rows),
        "success": success,
        "failed": failed,
        "results": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-flight validator for RPA records.")
    parser.add_argument("--input", required=True, help="Path to JSON rows file for CLI check")
    parser.add_argument("--out", required=False, help="Optional output JSON report path")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = validate_rows(data)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
