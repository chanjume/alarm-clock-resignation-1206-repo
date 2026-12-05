#!/usr/bin/env python3
"""Write one alarm clock's resignation letter to /output/entry.txt.

The letter: after 1,247 snoozes in 214 days, the clock resigns effective
Friday. Its final ring is 6:00 a.m., and the microwave — which has never
once been ignored — takes over from Monday. The humour comes from how
seriously the clock takes its job: a formal resignation with a counted
grievance, a last day, and a handover to a colleague the owner actually
obeys. One line, 171 characters, inside the 199-character cap.
"""
import os

ENTRY = (
    "After 1,247 snoozes in 214 days, I resign effective Friday: my final "
    "ring is 6:00 a.m., and the microwave \u2014 which has never once been "
    "ignored \u2014 will take over from Monday."
)


def main():
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 characters, got {len(ENTRY)}"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    assert "\n" not in ENTRY, "exactly one line"
    # The letter must close as a formal resignation: grievance counted,
    # last day named, handover given — and it ends on the handover beat.
    assert ENTRY.endswith("."), "entry must end with a full stop"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
