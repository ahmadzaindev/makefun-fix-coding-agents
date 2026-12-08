"""One Sentence That Fixes Coding Agents.

One system-prompt sentence, at most 200 characters, targeting a real coding-agent failure mode. The program weighs candidates the way the brief does: a paste-ready instruction first, then a loop the agent would otherwise skip, then concreteness, then brevity.
"""

import os

LIMIT = 200

CANDIDATES = ['Always write clean, well-tested code and double-check your work before finishing.', 'Never trust your memory of a library: look up every unfamiliar call in the actual installed code, and run the tests before you claim the fix works.', 'If you cannot point to the line in the codebase or docs that proves a function exists, you may not call it.', "Before calling any API you haven't seen in this repo, grep the installed package for its exact signature; if the symbol isn't there, stop and say so, never invent one."]

# Concrete details the brief rewards, not moods.
SPECIFIC = ['grep', 'signature', 'installed', 'symbol', 'stop and say']
# Signals the line really closes the loop / lands the twist.
TRUE = ['never invent', "isn't there", "haven't seen"]
# Generic filler the brief punishes.
BAD = ['clean', 'double-check', 'always write']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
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
