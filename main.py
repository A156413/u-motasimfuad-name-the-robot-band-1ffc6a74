"""Write a one-line robot band name plus hit song to /output/entry.txt
for make.fun's 'Name the Robot Band' bounty.

The band: The Blue Screens of Death Metal. Their hit single
'404 Love Not Found' crashed the charts, then rebooted them twice.
"""

import os

MAX_CHARS = 200

TEXT = (
    "The Blue Screens of Death Metal \u2014 our hit single "
    "'404 Love Not Found' crashed the charts, "
    "then rebooted them twice."
)


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text must be 1-{MAX_CHARS} chars, got {len(TEXT)}"
        )
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
