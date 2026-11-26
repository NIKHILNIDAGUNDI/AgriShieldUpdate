"""Regenerate data.js from ../food_security_data.csv.

Usage:
    python generate_data_js.py          # rewrite data.js
    python generate_data_js.py --check  # exit 1 if data.js is out of date
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parent / "food_security_data.csv"
JS_PATH = HERE / "data.js"
START = "const rawCsvData = `"
END = "`;"


def render() -> str:
    """Return data.js with its embedded CSV replaced; the parser code is kept."""
    js = JS_PATH.read_text(encoding="utf-8")
    head, found_start, rest = js.partition(START)
    _, found_end, tail = rest.partition(END)
    if not (found_start and found_end):
        raise ValueError("rawCsvData block not found in data.js")
    csv_text = "\n".join(CSV_PATH.read_text(encoding="utf-8-sig").splitlines())
    return head + START + csv_text + END + tail


def main() -> int:
    expected = render()
    if "--check" in sys.argv[1:]:
        current = JS_PATH.read_text(encoding="utf-8")
        print("data.js is up to date" if current == expected else "data.js is OUT OF DATE")
        return 0 if current == expected else 1
    JS_PATH.write_text(expected, encoding="utf-8", newline="\n")
    print("data.js written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
