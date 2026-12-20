"""Urgency can wait its turn: one out-of-office auto-reply.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-200 characters.
Judge brief, in order: reads as a real away message; instant
laugh; punchiness, ending on the strongest beat; timing; fresh
and specific rather than a stock away-message cliche. The angle
that scores best is a polite queue forming where the sender's
emergency expected a red carpet.
"""

import os

# Each draft: the line, then marks for away-message, laugh,
# punch, timing and freshness.
DRAFTS = [
    # Second pass, after running the first field: the queue is
    # the freshest beat, so it now closes the line, and the
    # weak-signal holiday sets it up in half the words.
    (
        "Out of office until Monday — I've gone where the Wi-Fi "
        "is weak, the chairs don't know my name, and urgency "
        "waits its turn like everyone else.",
        (5, 5, 5, 5, 5),
    ),
    (
        "Out of office until Monday: I have gone somewhere with "
        "no signal and no meetings, and if your message is "
        "urgent it will still be urgent when I get back.",
        (5, 3, 3, 3, 3),
    ),
    (
        "Thanks for your email. I am currently away and my "
        "inbox is being supervised by nobody, which is exactly "
        "the level of supervision it deserves.",
        (5, 4, 4, 4, 4),
    ),
    (
        "I am out of office and have left my laptop in a "
        "different postcode from my conscience; both will be "
        "reunited with me on Monday morning.",
        (5, 4, 3, 4, 5),
    ),
    (
        "Out of office until Monday. I will reply to your "
        "email as soon as I return to work.",
        (5, 1, 1, 1, 1),
    ),
]

ORDER = (16, 8, 4, 2, 1)


def winner():
    best_line, best_score = None, -1
    for line, marks in DRAFTS:
        score = 0
        for weight, mark in zip(ORDER, marks):
            score += weight * mark
        if score > best_score:
            best_line, best_score = line, score
    assert 1 <= len(best_line) <= 200, len(best_line)
    assert "\n" not in best_line
    return best_line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as out:
        out.write(winner())


if __name__ == "__main__":
    main()
