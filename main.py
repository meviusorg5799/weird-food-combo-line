"""Write the weird-food-combo entry line to the output directory.

Reads the line from entry.txt beside this script (resolved relative to
the script file, never a bare relative path) and writes it, plus a
trailing newline, to entry.txt in MAKEFUN_OUTPUT_DIR when set, else
/output. Deterministic: no clock, no network, no randomness.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    if not src.is_file():
        raise SystemExit(f"missing entry source: {src}")
    try:
        text = src.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"entry.txt is not valid UTF-8: {exc}") from exc
    line = text.strip()
    # Guard: the sealed scorer accepts only UTF-8 text of 1 to 199
    # characters, not only white space, and this contest wants a
    # single line. Require room for the trailing newline as well, so
    # the written file stays inside the gate however it is counted.
    # Fail loudly rather than write an invalid entry that would
    # score 0 unseen.
    if not line or len(line) + 1 > 199 or "\n" in line or "\r" in line:
        raise SystemExit(
            "entry.txt must hold a single line of 1-199 characters"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exact bytes so two runs are byte-identical on any platform.
    (out_dir / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
