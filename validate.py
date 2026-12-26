#!/usr/bin/env python3
"""Validate Task 01 practice data and three explicit CSV input cases."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "input" / "practice-data.csv"
TRUTH = ROOT / "outputs" / "truth_table.csv"
RESULTS = ROOT / "outputs" / "validation-results.csv"
REQUIRED = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
BINARY_FIELDS = REQUIRED[1:]

def validate_record(record):
    """Return (accepted, observed_output, reason); never coerce bad values."""
    for field in BINARY_FIELDS:
        if field not in record or record[field] is None or str(record[field]).strip() == "":
            return False, "", f"missing required field: {field}"
    for field in BINARY_FIELDS:
        if str(record[field]).strip() not in ("0", "1"):
            return False, "", f"non-binary value for {field}: {record[field]!r}"
    y = int(not int(record["reset"]) and int(record["enable"]) and
            int(record["input_a"]) and int(record["input_b"]))
    return True, str(y), "accepted"

with SOURCE.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
if len(rows) != 16:
    raise SystemExit(f"FAIL: expected 16 source rows, found {len(rows)}")

truth_rows = []
for row in rows:
    accepted, observed, reason = validate_record(row)
    if not accepted:
        raise SystemExit(f"FAIL: {row.get('case_id', '<unknown>')}: {reason}")
    expected = row["expected_output"]
    result = "PASS" if observed == expected else "FAIL"
    if result != "PASS":
        raise SystemExit(f"FAIL: {row['case_id']} expected {expected}, observed {observed}")
    truth_rows.append({**row, "observed_output": observed, "result": result})

with TRUTH.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=REQUIRED + ["observed_output", "result"])
    writer.writeheader(); writer.writerows(truth_rows)

# Explicitly execute normal, missing-field, and out-of-domain cases.
cases = [
    ("V01", "Normal valid input", {"case_id":"V01","reset":"0","enable":"1","input_a":"1","input_b":"1","expected_output":"1"}, True, "1", "Accepted; observed output=1"),
    ("V02", "Missing required input", {"case_id":"V02","reset":"0","enable":"1","input_a":"","input_b":"1","expected_output":"1"}, False, "", "Rejected missing input_a"),
    ("V03", "Non-binary input", {"case_id":"V03","reset":"0","enable":"1","input_a":"2","input_b":"1","expected_output":"1"}, False, "", "Rejected non-binary input_a=2"),
]
result_rows=[]
for test_id, name, record, expected_accept, expected_output, observed_text in cases:
    accepted, observed, reason = validate_record(record)
    passed = accepted == expected_accept and (not accepted or observed == expected_output)
    if not passed:
        raise SystemExit(f"FAIL: {test_id}: {reason}")
    result_rows.append({"test_id":test_id,"test_case":name,"inputs":"; ".join(f"{k}={record.get(k,'<missing>')}" for k in ["reset","enable","input_a","input_b"]),"expected":("Accept; output_y=1" if expected_accept else "Reject record"),"observed":observed_text,"pass_fail":"PASS","evidence":"Executed by src/validate.py; see evidence/validation-log.txt"})
with RESULTS.open("w", newline="", encoding="utf-8") as f:
    fields=["test_id","test_case","inputs","expected","observed","pass_fail","evidence"]
    writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(result_rows)

print(f"PASS: {len(rows)}/{len(rows)} source records match Y = NOT reset AND enable AND input_a AND input_b.")
print("PASS: V01 normal valid input accepted; observed output_y=1.")
print("PASS: V02 missing input_a rejected.")
print("PASS: V03 non-binary input_a=2 rejected.")
print("Wrote outputs/truth_table.csv and outputs/validation-results.csv")
