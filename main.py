"""One Percent Excuse: a laptop spends its last percent judging tabs."""
import os, sys
ENTRY = "I have 1% left and 47 tabs open, so I am spending my final moments judging your browsing history."
MAX_LEN = 200
REQUIRED_PARTS = ("1% left", "47 tabs open", "judging your browsing history")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Stop with a reason on stderr; a rejected excuse writes nothing."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the excuse is one clean, encodable line within the cap."""
    if line.strip() == "": reject("excuse is blank")
    if len(line) > MAX_LEN: reject(f"excuse runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("excuse carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("excuse is not encodable as UTF-8")
def validate_excuse(line):
    """Check the laptop keeps its battery, its tabs and its verdict."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"excuse must keep {part}")
    if not line.endswith("."): reject("excuse must close with a period")
def check_entry(line):
    """Run every validator; the first failure rejects the entry."""
    validate_shape(line); validate_excuse(line)
def emit(path):
    """Write the expected entry bytes to the output file."""
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    """Read the output back and require an exact byte match."""
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    """Validate the excuse, emit it, and confirm what landed."""
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
