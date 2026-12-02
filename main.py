#!/usr/bin/env python3
"""He's Gone — make.fun entry for "The Most Honest 1-Sentence Pitch
for a Bad Startup".

Writes one single-sentence startup pitch to entry.txt. The pitch
sounds like a real founder — disrupting funerals, a subscription
coffin, $4,000 CAC, a churn interview — while accidentally admitting
the model is doomed: the only churn interview ended with the words
'he's gone'.

Deterministic, stdlib only, no network. The output directory is taken
from $MAKEFUN_OUTPUT_DIR (the grader's variable), then $OUTPUT_DIR
(a local-run convenience), else /output.
"""

import os

ENTRY = (
    "We're disrupting funerals with a subscription coffin at $4,000 "
    "CAC, and our only churn interview ended with the words "
    "'he's gone'."
)


def main() -> None:
    # Gate guard: 1-160 UTF-8 characters, one sentence, one line.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be a single sentence"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)

    # Read-back verification: bytes on disk must equal the entry exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 160, "read-back length outside 1-160"
    assert written.count(".") == 1 and written.endswith("."), (
        "read-back must be a single sentence"
    )
    assert not written.endswith("\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()
