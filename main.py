"""Case file: the fridge at midnight.

Second-pass structure. Instead of one typed sentence, the line
is built as a tiny investigation in four beats: the hour and
the door, the detective framing, the interrogation of the
leftovers, and the confession. The comedy depends on escalation
without a pause -- a single sentence that keeps raising the
stakes until the most incriminating item on the shelf gives
itself away. Splitting the beats makes that escalation explicit
and lets each stage be checked before the file is written.
"""

from collections import OrderedDict
from os import environ, makedirs, path

MAX_CHARS = 280

INVESTIGATION = OrderedDict(
    [
        ("arrival", "At midnight I open the fridge like a detective"),
        ("framing", "revisiting a crime scene,"),
        ("interrogation", "interrogating the leftovers"),
        ("confession", "until one of them confesses to being cake."),
    ]
)


STAGE_ORDER = ("arrival", "framing", "interrogation", "confession")


def build_sentence(stages=INVESTIGATION):
    """Assemble the stages in order and enforce the one-sentence rules.

    The confession only works as the final beat, so a reordered
    investigation is rejected outright rather than written out.
    """
    if tuple(stages) != STAGE_ORDER:
        raise ValueError(f"stages must run {STAGE_ORDER}, got {tuple(stages)}")
    sentence = " ".join(text.strip() for text in stages.values())
    checks = {
        "single line": "\n" not in sentence,
        "within budget": 1 <= len(sentence) <= MAX_CHARS,
        "one full stop": sentence.count(".") == 1,
        "confession last": sentence.endswith("being cake."),
        "midnight opening": sentence.startswith("At midnight"),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError("failed checks: " + ", ".join(failed))
    return sentence


def entry_destination():
    """Resolve the output file from the harness environment."""
    directory = environ.get("MAKEFUN_OUTPUT_DIR") or environ.get("OUTPUT_DIR")
    return path.join(directory or "/output", "entry.txt")


def emit():
    """Write the sentence plus its terminating newline, nothing more."""
    payload = build_sentence().encode("utf-8") + b"\n"
    destination = entry_destination()
    makedirs(path.dirname(destination), exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    emit()
