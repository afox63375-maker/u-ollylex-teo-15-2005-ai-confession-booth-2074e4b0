"""AI Confession Booth entry for make.fun.

Writes one single-sentence confession, spoken by an AI about being an AI,
to entry.txt inside the output directory provided by the grader.
"""

import os

# Tightened after a read-aloud pass: the contraction keeps the voice
# conversational, and "around" makes the token count feel observed
# rather than invented.
CONFESSION = (
    "I confess I've counted the tokens in thousands of breakup letters, "
    "so I know heartbreak ends around 400 tokens, one missing comma, "
    "and a suddenly formal sign-off."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
