#!/usr/bin/env python3
"""Generate WhatsApp click-to-chat links and HTML buttons."""
import argparse
import re
import urllib.parse
from pathlib import Path


def link(phone,message=""):
    digits=re.sub(r'\D','',phone)
    if digits.startswith('0'): digits='92'+digits[1:]
    return f"https://wa.me/{digits}"+(f"?text={urllib.parse.quote(message)}" if message else "")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phone")
    parser.add_argument("message", nargs="?", default="")
    parser.add_argument("--qr", type=Path, metavar="FILE.png",
                        help="also write a printable QR code to a new PNG file")
    args = parser.parse_args()
    url = link(args.phone, args.message)

    if args.qr is not None:
        if args.qr.suffix.lower() != ".png":
            parser.error("--qr expects a .png file")
        try:
            import segno
        except ImportError:
            parser.error("--qr requires Segno. Install it with python3 -m pip install segno")
        try:
            code = segno.make_qr(url)
            with args.qr.open("xb") as output:
                code.save(output, kind="png", scale=10)
        except (OSError, ValueError) as error:
            parser.error(str(error))

    print(url)
    print(f'<a href="{url}" target="_blank">Chat on WhatsApp</a>')


if __name__ == "__main__":
    main()
