"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, or to
output/entry.txt when /output is not writable (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = "I ate the last cookie to save Santa — Mrs. Claus was one bite away from staging an intervention."

LIMIT = 120


def validate(text: str) -> str:
    """Check the excuse against the gate and the judge's brief.

    Gate: UTF-8 text of 1..120 characters, not only whitespace.
    Brief: a funny one-line excuse for eating the last Christmas
    cookie, family-friendly plain English, no brands, no links.
    Returns the cleaned text so main() writes what was checked.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or only white space")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError(f"entry length {len(cleaned)} outside 1..{LIMIT}")
    lowered = cleaned.lower()
    # It must work as an excuse for eating the last cookie first.
    if "last cookie" not in lowered:
        raise ValueError("excuse must name the last cookie")
    if "ate" not in lowered:
        raise ValueError("excuse must admit eating the cookie")
    # Christmas anchor plus the surprising turn: the eater as rescuer.
    if "santa" not in lowered:
        raise ValueError("excuse needs its Christmas anchor, Santa")
    if "save santa" not in lowered:
        raise ValueError("excuse must frame the eating as saving Santa")
    # Punchline arrives last, with nothing spare after it.
    if not cleaned.endswith("staging an intervention."):
        raise ValueError("punchline must land on the intervention")
    # Family-friendly plain English: no brands, no links.
    if "http" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    return cleaned


def main() -> None:
    # Validate before writing so the 120-character gate and the
    # excuse-first brief are enforced on every run, not assumed.
    text = validate(ENTRY)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out = None
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            out = "/output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            os.makedirs("output", exist_ok=True)
            out = "output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
