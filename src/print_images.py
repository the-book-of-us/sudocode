"""Prepare the placed illustrations on white paper without moving any type."""

from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import zlib


def placements(source, work):
    # Poppler reports the resolution at the size TeX actually printed each figure.
    listing = subprocess.check_output(["pdfimages", "-list", source], text=True)
    subprocess.run(["pdfimages", "-j", source, work / "image"], check=True)
    files = {int(path.stem.split("-")[-1]): path for path in work.glob("image-*")}
    figures, masks = {}, {}
    for line in listing.splitlines()[2:]:
        _, number, kind, width, height, *fields = line.split()
        obj, gen, xppi, yppi = fields[5:9]
        key = f"obj:{obj} {gen} R"
        if kind == "smask":
            masks[key] = files[int(number)]
        elif kind == "image":
            # A reused image needs enough pixels for its largest placement.
            ppi = min(int(xppi), int(yppi))
            if key not in figures or ppi < figures[key][0]:
                figures[key] = ppi, files[int(number)], int(width), int(height)
        else:
            raise ValueError(f"Unexpected PDF image type {kind}")
    for key, (ppi, path, width, height) in figures.items():
        if ppi < 300 or key in masks:
            # Allow for pdfimages rounding to a whole number of pixels per inch.
            scale = 300 / (ppi - .5) if ppi < 300 else 1
            yield key, path, masks.get(key), math.ceil(width * scale), math.ceil(height * scale)


def prepare(figure):
    key, path, mask, width, height = figure
    size = f"{width}x{height}"
    command = ["magick", "-limit", "thread", "1", path]
    if mask:
        command += [mask, "-compose", "CopyOpacity", "-composite",
                    "-background", "white", "-alpha", "remove", "-alpha", "off"]
    pixels = subprocess.check_output([*command, "-filter", "Lanczos", "-resize", size + "!",
                                      "-depth", "8", "rgb:-"])
    if len(pixels) != 3 * width * height:
        raise ValueError(f"Unexpected image dimensions in {path}")
    # Keep simple graphics lossless. Use full chroma sampling for large scans.
    data, encoding = zlib.compress(pixels, 3), "/FlateDecode"
    if len(data) > 1_000_000:
        data = subprocess.check_output(["magick", "-limit", "thread", "1", "-size", size,
                                        "-depth", "8", "rgb:-", "-type", "TrueColor", "-sampling-factor", "4:4:4",
                                        "-quality", "96", "jpeg:-"], input=pixels)
        encoding = "/DCTDecode"
    stream = path.with_suffix(".bin")
    stream.write_bytes(data)
    attributes = {"/Type": "/XObject", "/Subtype": "/Image", "/Width": width,
                  "/Height": height, "/ColorSpace": "/DeviceRGB", "/BitsPerComponent": 8,
                  "/Filter": encoding}
    return key, {"stream": {"dict": attributes, "datafile": str(stream)}}


def prepress(source, output):
    with tempfile.TemporaryDirectory(dir=output.parent) as directory:
        work = Path(directory).resolve()
        with ThreadPoolExecutor(max_workers=4) as pool:
            updates = dict(pool.map(prepare, placements(source, work)))
        patch = work / "images.json"
        patch.write_text(json.dumps({"qpdf": [{"jsonversion": 2}, updates]}))
        subprocess.run(["qpdf", source, f"--update-from-json={patch}", output], check=True)
        print(f"Prepared {len(updates)} print images in {output}")


if __name__ == "__main__":
    prepress(Path(sys.argv[1]), Path(sys.argv[2]))
