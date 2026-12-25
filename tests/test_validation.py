from src.validate_records import validate_record, validate_rows


def test_valid_record():
    row = {"Name": "Aarav Sharma", "Email": "aarav@example.com", "Phone": "9876543210", "City": "Noida"}
    assert validate_record(row) == "SUCCESS"


def test_invalid_cases():
    assert validate_record({"Name": "", "Email": "a@b.com", "Phone": "9876543210", "City": "Noida"}) == "FAILED: name missing"
    assert validate_record({"Name": "A", "Email": "bad-email", "Phone": "9876543210", "City": "Noida"}) == "FAILED: invalid email"
    assert validate_record({"Name": "A", "Email": "a@b.com", "Phone": "123", "City": "Noida"}) == "FAILED: phone must be 10 digits"
    assert validate_record({"Name": "A", "Email": "a@b.com", "Phone": "9876543210", "City": ""}) == "FAILED: city missing"


def test_batch_counts():
    rows = [
        {"Name": "Ok", "Email": "ok@example.com", "Phone": "9876543210", "City": "Noida"},
        {"Name": "", "Email": "ok@example.com", "Phone": "9876543210", "City": "Noida"},
    ]
    report = validate_rows(rows)
    assert report["total"] == 2
    assert report["success"] == 1
    assert report["failed"] == 1
