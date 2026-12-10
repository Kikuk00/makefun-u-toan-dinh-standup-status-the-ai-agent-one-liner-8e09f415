"""Standup Status: The AI Agent One-Liner.

Writes a single AI agent daily-standup status line (shipped / working on /
blocked) to /output/entry.txt. Standard library only, deterministic.
"""

import os

ENTRY = (
    "Shipped: retried 214 dead webhooks in 9 min. "
    "Working on: migrating the Postgres queue to v3. "
    "Blocked: one $0.02 API key rotation needs a human click."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(
            "entry must be 1-160 chars, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        # Surface the exact path and error kind so a read-only repo mount
        # or a missing /output is diagnosable from the grader log alone.
        raise SystemExit(
            "failed to write/read %s: %s (%s)"
            % (OUTPUT_PATH, exc, type(exc).__name__)
        ) from exc
    assert written == ENTRY, "read-back mismatch: file content != entry"
    print("wrote %d chars to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
