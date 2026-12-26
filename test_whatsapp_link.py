import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import zxingcpp
from PIL import Image


class QRTest(unittest.TestCase):
    def test_qr_contains_the_printed_link(self):
        script = Path(__file__).with_name("whatsapp_link.py")
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "chat.png"
            result = subprocess.run(
                [sys.executable, str(script), "0300-0000000", "سلام & hello!",
                 "--qr", str(output)],
                check=True, capture_output=True, text=True,
            )
            url, button = result.stdout.splitlines()
            self.assertIn(f'href="{url}"', button)
            with Image.open(output) as image:
                code = zxingcpp.read_barcode(image)
                self.assertIsNotNone(code)
                self.assertEqual(code.text, url)
