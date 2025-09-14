# run_task3.py
import json
import shlex
import subprocess
from pathlib import Path

from task3_cases import CASES
from spec_oracle import expected_split, SpecError

SUT = Path(__file__).with_name("assignment2.py")  # DO NOT MODIFY the SUT

def run_sut(args):
    """
    Runs assignment2.py as a CLI: python assignment2.py <args...>
    Returns (returncode, stdout, stderr).
    """
    cmd = ["python", str(SUT), *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

def parse_sut_output(stdout: str):
    """
    Tries to parse lines like:
      Lowercase: ['a', 'b', 'c']
      Uppercase: ['C', 'Z']
    Returns (lower_list, upper_list) as Python lists, or (None, None) if parse fails.
    """
    lower, upper = None, None
    for line in stdout.splitlines():
        if line.startswith("Lowercase:"):
            try:
                lower = json.loads(line.split("Lowercase:", 1)[1].strip().replace("'", '"'))
            except Exception:
                pass
        elif line.startswith("Uppercase:"):
            try:
                upper = json.loads(line.split("Uppercase:", 1)[1].strip().replace("'", '"'))
            except Exception:
                pass
    return lower, upper

def main():
    rows = []
    for idx, (case, purpose) in enumerate(CASES, 1):
        # Expected (per spec)
        try:
            exp_lower, exp_upper = expected_split(case)
            exp_status = "Valid"
        except SpecError as e:
            exp_lower, exp_upper = None, None
            exp_status = f"Invalid ({e})"

        rc, out, err = run_sut(case)
        act_lower, act_upper = parse_sut_output(out)

        rows.append({
            "Case": idx,
            "Input": case,
            "Purpose": purpose,
            "Expected Lower": exp_lower,
            "Expected Upper": exp_upper,
            "SUT RC": rc,
            "SUT Lower": act_lower,
            "SUT Upper": act_upper,
            "SUT stderr": err if err else "",
        })

    # Pretty print a Markdown table (pasteable into the report)
    headers = ["Case", "Input", "Purpose", "Expected Lower", "Expected Upper", "SUT RC", "SUT Lower", "SUT Upper", "SUT stderr"]
    print("| " + " | ".join(headers) + " |")
    print("|" + "|".join(["---"] * len(headers)) + "|")
    for r in rows:
        def fmt(x):
            if isinstance(x, list):
                return "`" + ", ".join(x) + "`" if x else "`[]`"
            if isinstance(x, str):
                return x.replace("\n", "\\n")
            return str(x)
        print("| " + " | ".join(fmt(r[h]) for h in headers) + " |")

    # Also dump JSON (optional; useful for later)
    Path("task3_results.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
