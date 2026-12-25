from pathlib import Path
import openpyxl

SAMPLE_ROWS = [
    ("Aarav Sharma", "aarav.sharma@example.com", "9876543210", "Noida", ""),
    ("Priya Verma", "priya.verma@example.com", "9812345678", "Delhi", ""),
    ("", "rohan.k@example.com", "9123456789", "Gurugram", ""),
    ("Sneha Patel", "sneha.patel-at-example.com", "9988776655", "Mumbai", ""),
    ("Vikram Singh", "vikram.s@example.com", "12345", "Jaipur", ""),
    ("Ananya Iyer", "ananya.iyer@example.com", "9765432109", "Bengaluru", ""),
    ("Karan Mehta", "karan.mehta@example.com", "9654321098", "", ""),
    ("Meera Nair", "meera.nair@example.com", "9543210987", "Kochi", ""),
    ("Arjun Rao", "arjun.rao@example.com", "9432109876", "Hyderabad", ""),
    ("Divya Joshi", "divya.joshi@example.com", "9321098765", "Pune", ""),
]


def build_workbook(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Records"
    ws.append(["Name", "Email", "Phone", "City", "Status"])
    for r in SAMPLE_ROWS:
        ws.append(list(r))
    wb.save(path)


if __name__ == "__main__":
    build_workbook(Path("data/records_sample.xlsx"))
    print("Wrote data/records_sample.xlsx")
