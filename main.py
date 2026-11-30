"""One Word for Monday: "again".

Why "again"? Monday is not a fresh start or a dramatic event — it is the
same week, the same alarm, the same inbox, arriving one more time. The word
"again" captures that exact feeling: the gentle dread and quiet comedy of a
cycle that keeps coming back, week after week, whether we are ready or not.
It is short, universal, and says everything about Monday in five letters —
the week restarting on a loop, and all of us along for the ride once more.
"""

import os

WORD = "again"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"Wrote {path!r}: {WORD!r}")


if __name__ == "__main__":
    main()
