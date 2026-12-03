"""One Emoji for Your Wallet Today.

Writes exactly one emoji to entry.txt: the melting face.

Why this emoji: the wallet today is not empty and not dead -- it is
quietly melting away, drip by drip, trade by trade. Every trader has
felt that slow melt, and the melting face says it in a single glance:
funny, painfully accurate, and instantly understood with no words at
all. One code point, no variation selector, no trailing newline.
"""

import os
import sys

# U+1FAE0 MELTING FACE -- the wallet, melting.
EMOJI = "\U0001fae0"


def main():
    # Guard the gate: exactly one emoji, nothing else -- a single code
    # point, no whitespace, no newline, no second emoji.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    assert EMOJI.strip() == EMOJI, "entry must not be whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = EMOJI.encode("utf-8")
    assert 1 <= len(data) <= 280, "entry must fit the 1-280 byte gate"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write("wrote %s (%d bytes)\n" % (path, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
