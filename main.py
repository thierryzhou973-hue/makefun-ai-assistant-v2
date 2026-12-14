"""AI assistant one-liner entry.

The joke is built from three beats: an apology, a nap,
and the assistant apologising for the nap itself.
Keeping the beats separate makes the final line land
as a single clean sentence for the judge.
"""
import os

BEATS = [
    "My AI drafted my apology",
    "scheduled my nap",
    "then asked if it should apologize for the nap.",
]
ENTRY = ", ".join(BEATS)


def write_entry():
    """Write the one-liner to entry.txt in the output folder."""
    assert ENTRY.endswith("nap."), "punchline must close the joke"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
