"""One Sentence That Fixes Coding Agents — entry picker.

Goal: one paste-ready system-prompt sentence (<=200 chars incl. newline)
that stops a coding agent from hallucinating APIs. Candidates are scored
on concreteness (grep, signature, installed package), loop-closing
(stop and say so), and penalised for generic filler.
"""

import os

LIMIT = 200

CANDIDATES = [
    "Always write clean, well-tested code and double-check your work before finishing.",
    "Never trust your memory of a library: look up every unfamiliar call in the actual installed code, and run the tests before you claim the fix works.",
    "If you cannot point to the line in the codebase or docs that proves a function exists, you may not call it.",
    "Before calling any API you haven't seen in this repo, grep the installed package for its exact signature; if the symbol isn't there, stop and say so, never invent one.",
]

SPECIFIC = ["grep", "signature", "installed", "symbol", "stop and say"]
TRUE = ["never invent", "isn't there", "haven't seen"]
BAD = ["clean", "double-check", "always write"]


def score(text):
    # Reward concrete, checkable instructions; punish vague advice.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
