"""Write one original roast of my own Wi-Fi network.

Reads no input, uses no network. Writes the roast to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ROAST = (
    "My Wi-Fi flashes five bars, then drops me mid-sentence like a coward — "
    "full signal, zero spine, and a router that only loves the kitchen corner, "
    "then strolls back in smug as ever."
)


def main() -> None:
    text = ROAST.strip() + "\n"
    if not (1 <= len(text.strip()) <= 180):
        raise SystemExit(f"roast is {len(text.strip())} chars, must be 1-180")
    if not text.strip():
        raise SystemExit("roast is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
