# whatsapp-link-gen
Generate WhatsApp click-to-chat links + HTML buttons from Pakistani numbers. English/Urdu message support.
`python3 whatsapp_link.py 03XX-XXXXXXX "Hello, I need a website"`
Keywords: WhatsApp link generator, wa.me link, WhatsApp button HTML. MIT.

## Printable QR code

Install Segno only if you want a QR code. The normal link and HTML output still use just Python.

```sh
python3 -m pip install segno
python3 whatsapp_link.py 03XX-XXXXXXX "Hello, I need a website" --qr chat.png
```

Choose a new PNG filename. The code is generated locally and contains the same link printed in the terminal, including the message. Anyone who scans it can read both the number and the message.

To run the round-trip test, install `segno pillow zxing-cpp` with pip, then run `python3 -m unittest`.
