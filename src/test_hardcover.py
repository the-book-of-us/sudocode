"""Check the case against the KDP calculator and the print image encoding."""

from pathlib import Path
from random import Random
import subprocess
import tempfile
import unittest

from kdp_cover import cover_layout
from print_images import prepare


def hardcover(pages):
    return cover_layout(pages, "kdp", "premium-color", "8.25x11", "hardcover")


class HardcoverTest(unittest.TestCase):
    def test_kdp_templates(self):
        # Full sheet and spine in inches, as printed on Amazon's templates.
        for pages, width, spine in [(392, 19.184, 1.109), (508, 19.456, 1.381), (548, 19.550, 1.475)]:
            count, lengths = hardcover(pages)
            self.assertEqual(count, pages)
            self.assertAlmostEqual(lengths["CoverWidth"] / 72, width, places=3)
            self.assertAlmostEqual(lengths["CoverHeight"] / 72, 12.417, places=3)
            self.assertAlmostEqual(lengths["CoverSpineSafeWidth"] / 72, spine - .125, places=3)
            self.assertEqual(lengths["CoverSpineCenter"] * 2, lengths["CoverWidth"])

    def test_leaf_thickness_and_limits(self):
        for pages in range(76, 550, 2):
            self.assertEqual(hardcover(pages - 1), hardcover(pages))
            increase = hardcover(pages + 2)[1]["CoverWidth"] - hardcover(pages)[1]["CoverWidth"]
            self.assertAlmostEqual(increase / 72, 2 * .002347)
        for invalid in (74, 551):
            with self.assertRaises(ValueError):
                hardcover(invalid)

    def test_gray_scan_keeps_three_channels_for_pdf_rgb(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scan.pgm"
            path.write_bytes(b"P5\n1100 1100\n255\n" + Random(0).randbytes(1100 * 1100))
            _, obj = prepare(("obj:1 0 R", path, None, 1100, 1100))
            stream = obj["stream"]
            self.assertEqual(stream["dict"]["/Filter"], "/DCTDecode")
            space = subprocess.check_output(["magick", "identify", "-format", "%[colorspace]",
                                              stream["datafile"]], text=True)
            self.assertEqual(space, "sRGB")
