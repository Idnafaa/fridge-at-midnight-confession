"""A midnight fridge run, investigated properly.

The joke treats the leftovers as suspects: the fridge door opens
like a detective returning to a crime scene, the interrogation
escalates shelf by shelf, and the confession — cake — lands last.
One sentence, well inside the 280-character gate.
"""

import os

SUSPECTS = "interrogating the leftovers"
CONFESSION = "until one of them confesses to being cake."
LIMIT = 280


def fridge_line():
    parts = [
        "At midnight I open the fridge like a detective",
        "revisiting a crime scene,",
        SUSPECTS,
        CONFESSION,
    ]
    line = " ".join(parts)
    if "\n" in line or not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line breaks the gate at {len(line)} chars")
    if line.count(".") != 1 or not line.endswith("cake."):
        raise ValueError("one sentence, confession last")
    return line


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(fridge_line() + "\n")


if __name__ == "__main__":
    write_entry()
