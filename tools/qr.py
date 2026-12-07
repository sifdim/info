"""Generate the printable QR for a product page.

Usage:  python tools/qr.py <code> [<code> ...]
Writes: assets/img/qr/<code>.svg  ->  https://sifdim.sa/p/<code>/?src=qr

The code is permanent once printed: never rename a product after printing.
"""
import os
import re
import sys

import qrcode
import qrcode.image.svg

BASE = "https://sifdim.sa/p/{}/?src=qr"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "qr")


def make(code: str) -> str:
    if not re.fullmatch(r"[a-z0-9-]+", code):
        raise SystemExit(f"bad code: {code!r} (lowercase letters, digits, dashes only)")
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=4, box_size=10)
    qr.add_data(BASE.format(code))
    qr.make(fit=True)
    img = qr.make_image(image_factory=qrcode.image.svg.SvgPathImage)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.normpath(os.path.join(OUT, f"{code}.svg"))
    img.save(path)
    return path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for c in sys.argv[1:]:
        print(make(c), "->", BASE.format(c))
