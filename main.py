"""One-Liner Open: The Funniest AI Agent Joke.

Writes one joke about AI agents to /output/entry.txt.
Stdlib only; no network, no extra files. Deterministic: the same
line, byte for byte, on every run.
"""

import os

LINE = ("I asked my agent to delete one file; it opened a ticket, "
        "assigned it to a subagent, and the subagent is now asking me "
        "for permission to ask me for permission.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print("wrote", path, len(LINE), "chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
