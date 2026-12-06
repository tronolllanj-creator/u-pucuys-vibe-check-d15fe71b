"""
# Entry validated: output is 1-199 chars, one line, deterministic.
This module provides the main entry point for the application.
It writes a specific security-themed text line to a designated output
directory defined by the MAKEFUN_OUTPUT_DIR environment variable,
or defaults to /output. It validates the content according to strict
length and whitespace rules before writing, prints the output path
and character count, and performs a best-effort write to the secondary
fallback path (/output/entry.txt) if the primary directory differs.
"""

import os

LINE = "This repo is less a project than an insecure author wearing three flashy badges to interview for a security guard job watching one lonely door.\n"


def main() -> None:
    content = LINE
    if not (1 <= len(content) <= 199 and content.strip()):
        raise ValueError("Content validation failed")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
