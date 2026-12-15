import hashlib
import pathlib

TMP_DIR = pathlib.Path(".tmp_outputs")


def guard_output(text: str, max_lines: int = 120, max_chars: int = 6000, tmp_dir: pathlib.Path | None = None) -> str:
    '''Hard-cap tool output size; spill full output to disk for targeted grep.'''
    lines = text.splitlines()
    if len(lines) <= max_lines and len(text) <= max_chars:
        return text

    target_dir = tmp_dir or TMP_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha1(text.encode("utf-8", errors="ignore")).hexdigest()[:8]
    out_file = target_dir / f"out_{digest}.txt"
    out_file.write_text(text, encoding="utf-8")

    head = "\n".join(lines[:70])
    tail = "\n".join(lines[-30:])
    return (
        f"{head}\n\n"
        f"... [TRUNCATED: {len(lines)} lines / {len(text)} chars total. "
        f"Full output saved to {out_file}. Use grep or a script to inspect.] ...\n\n"
        f"{tail}"
    )
