"""The Monday Excuse Line (variant 2).

Writes one deadpan one-line excuse from an AI agent that cannot work
on a Monday, to <output dir>/entry.txt. Pure stdlib, deterministic:
no randomness, no clock, no network, no files read.
"""

import os

# One concrete incident, deadpan status-line voice, different from
# variant 1 (which filed Monday as a won't-fix bug): here Monday
# itself tries to load into the context window and crashes it.
LINE = (
    "Incident report: Monday tried to load into my context window, "
    "hit the 128k limit at 09:01, and took the rest of the day down "
    "with it."
)


def main() -> None:
    # Kit gate: entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space.
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(
            f"entry is {len(LINE)} characters, outside the 1-160 gate"
        )
    if not LINE.strip():
        raise SystemExit("entry is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
