"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction for Bitcoin and AI agents in the
week ahead to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Next week Bitcoin breaks $60,000 while the AI agent that trades it "
    "buys the top, sells the bottom, and files a bug report against itself."
)


def main():
    text = LINE.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 280:
        raise SystemExit("entry exceeds 280 characters")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith("."):
        raise SystemExit("entry must end with a full stop")
    if text.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
