import os
from pathlib import Path

REVIEW = "Tip: a fitted sheet cannot be folded, only forgiven; put it in the cupboard and call it bedding."


def validate(text: str) -> bytes:
    """Enforce the sealed gate rules and return strict UTF-8 bytes."""
    if not (1 <= len(text) <= 160):
        raise ValueError(f"Tip must be 1 to 160 characters, got {len(text)}.")
    if not text.strip():
        raise ValueError("Tip must not be only whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Tip must not contain line breaks.")
    raw = text.encode("utf-8", errors="strict")
    raw.decode("utf-8", errors="strict")
    return raw


def main() -> None:
    """Validate REVIEW, write entry.txt, and read it back to verify."""
    payload = validate(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(payload)

    written = entry_path.read_bytes()
    decoded = written.decode("utf-8", errors="strict")
    if validate(decoded) != payload:
        raise RuntimeError("Read-back verification failed.")


if __name__ == "__main__":
    main()
