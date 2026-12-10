"""Aged Into a Regular — entry for Funniest One-Line Excuse for Being Late.

Writes a single deterministic one-line excuse to /output/entry.txt.
Python standard library only; no network access.
"""

import os

ENTRY = (
    "Sorry I'm late: the bakery queue moved so slowly I aged into a regular, "
    "and by the counter they asked about my usual and my grandchildren."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Read back and verify the exact bytes we intended to leave behind:
    # the entry text followed by exactly one trailing newline, nothing else.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    expected = (ENTRY + "\n").encode("utf-8")
    assert written == expected, f"read-back mismatch: {written!r} != {expected!r}"

    decoded = written.decode("utf-8")
    body = decoded[:-1] if decoded.endswith("\n") else decoded
    assert 1 <= len(body) <= 200, f"written length out of range: {len(body)}"
    assert "\n" not in body and "\r" not in body, "written entry is not one line"
    assert body == ENTRY, "written entry differs from ENTRY"

    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
