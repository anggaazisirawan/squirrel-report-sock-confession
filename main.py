"""A text from the dog, if the dog had a phone.

Two emergencies at once: the squirrel situation at the window, and a
sock confession slipped in between, because cheese negotiations
require total honesty.
"""

import os

PARTS = [
    "human. the squirrel is back.",
    "i have barked at the window for six whole minutes.",
    "also i ate your sock. unrelated.",
    "bring cheese and we will discuss both.",
]
CAP = 160


def compose():
    message = " ".join(PARTS)
    assert len(message) <= CAP, f"{len(message)} over the {CAP} cap"
    return message


def deliver(message):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == message + "\n"
    return path


if __name__ == "__main__":
    text = compose()
    print(f"dog text sent ({len(text)} chars) to {deliver(text)}")
