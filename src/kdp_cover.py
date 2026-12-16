#!/usr/bin/env python3
"""Render a Sudocode print wrap for a finished KDP or Lulu interior."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent.parent
ARTWORK = ROOT / "pub/covers/sudocode.tex"
LOGO = ROOT / "src/ld-logo.tex"
TITLE = ROOT / "src/paperback-title.tex"
README = ROOT / "pub/covers/sudocode-readme.md"
USERS_README = ROOT / "pub/covers/sudocode-users-readme.md"
SUBPROCESS_ENV = {**os.environ, "LC_ALL": "C"}
TRIMS = {"7x10": (504, 720), "8.25x11": (594, 792), "8.5x11": (612, 792)}  # PDF points
BLEED = 9  # 0.125 in
MM = 72 / 25.4  # PDF points per millimeter
# KDP paperback stock in inches per page, with page limits for 7 x 10 in.
# https://kdp.amazon.com/en_US/help/topic/G201953020
# https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
PAPER = {
    "white": (0.002252, 24, 828),
    "cream": (0.0025, 24, 776),
    "standard-color": (0.002252, 72, 600),
    "premium-color": (0.002347, 24, 828),
}
VOLUME_LABELS = {
    0: ("Vol. 1: 0", "The Book of Roots"),
    1: ("Vol 10: 1", "The Book of Users"),
}


def run(*command, cwd=None, env=SUBPROCESS_ENV, input=None):
    return subprocess.check_output(command, cwd=cwd, env=env, input=input, text=True)


def readme_tex(path):
    markdown = path.read_text(encoding="utf-8-sig")
    # Set the terminal transcript in type so the wrap stays vector-only.
    markdown = re.sub(
        r"(?ms)^!\[\[[^\]\n]+\]\]\n%% book-image-transcript\n```text\n(.*?)\n```\n%%$",
        lambda match: "\n\n".join(f"`{line}`" for line in match[1].splitlines()) + "\n",
        markdown,
    )
    markdown = re.sub(r"(?ms)^%%.*?^%%$", "", markdown)
    latex = run("pandoc", "--from=markdown+wikilinks_title_after_pipe-raw_tex",
                "--to=latex", input=markdown)
    latex = re.sub(r"(?m)^\\texttt\{\\textasciitilde\{\}\\ (\\[#$])\\ (.*)\}$",
                   r"\\ReadmePrompt{\1}{\2}", latex)
    latex = re.sub(r"(?m)^(?:\\emph)?\{The Book of (?:Roots|Users)\}$", r"\\ReadmeSubtitle", latex)
    latex = re.sub(r"(?m)^Goto: (.+)$", r"\\ReadmeGoto{\1}", latex)
    horizontal_rule = r"\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}"
    first_section, *sections = latex.split(horizontal_rule)
    output = [first_section]
    for index, section in enumerate(sections):
        bits = "".join(f"{{{bit}}}" for bit in f"{index % 8:03b}")
        output.extend([rf"\ReadmeSectionBreak{bits}", section])
    return "\n".join(output)


def check_interior_trim(interior, trim="7x10"):
    pages = int(run("qpdf", "--show-npages", interior))
    info = run("pdfinfo", "-f", "1", "-l", str(pages), "-box", interior)
    boxes = re.findall(r"^Page\s+\d+\s+(?:MediaBox|CropBox):\s+(.+)$", info, re.M)
    rotations = re.findall(r"^Page\s+\d+\s+rot:\s+(\d+)$", info, re.M)
    expected_box = (0, 0, *TRIMS[trim])
    if len(boxes) != 2 * pages or any(
        any(abs(actual - expected) > 0.02 for actual, expected in zip(map(float, box.split()), expected_box))
        for box in boxes
    ):
        display_trim = trim.replace("x", " x ")
        raise ValueError(f"all interior pages must have a {display_trim} in MediaBox and CropBox")
    if rotations != ["0"] * pages:
        raise ValueError("all interior pages must be upright")
    return pages


def paperback_spine(pages, publisher, paper):
    if publisher == "lulu":
        # https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf#page=13
        if not 32 <= pages <= 800:
            raise ValueError(f"Lulu perfect-bound paperbacks require 32 to 800 pages, got {pages}")
        return pages, (pages / 444 + 0.06) * 72

    printed_pages = pages + pages % 2
    thickness, minimum, maximum = PAPER[paper]
    if not minimum <= printed_pages <= maximum:
        raise ValueError(f"{paper} requires {minimum} to {maximum} pages, got {pages}")
    return printed_pages, printed_pages * thickness * 72


def cover_layout(pages, publisher, paper, trim, binding):
    panel_width, panel_height = TRIMS[trim]
    if binding == "hardcover":
        if (publisher, paper, trim) != ("kdp", "premium-color", "8.25x11"):
            raise ValueError("the hardcover edition uses KDP premium color at 8.25 x 11 in")
        printed_pages = pages + pages % 2
        if not 76 <= printed_pages <= 550:
            raise ValueError(f"KDP hardcover requires 76 to 550 printed pages, got {printed_pages}")
        # Case allowances in the Genesis wrap, checked against KDP's print templates.
        # https://kdp.amazon.com/en_US/cover-templates
        edge = 15 * MM
        panel_width += 5 * MM
        panel_height += 6 * MM
        spine = printed_pages * PAPER[paper][0] * 72 + 4.8 * MM
    else:
        printed_pages, spine = paperback_spine(pages, publisher, paper)
        edge = BLEED

    width = 2 * (edge + panel_width) + spine
    return printed_pages, {
        "CoverWidth": width,
        "CoverHeight": panel_height + 2 * edge,
        "CoverBleed": edge,
        "CoverTrimWidth": panel_width,
        "CoverTrimHeight": panel_height,
        "CoverFrontLeft": edge + panel_width + spine,
        "CoverSpineCenter": width / 2,
        "CoverSpineSafeWidth": spine - (18 if publisher == "lulu" else 9),
    }


def check_fonts(path, publisher):
    fonts = run("pdffonts", path).splitlines()[2:]
    if publisher == "kdp" and fonts:
        raise ValueError(f"{path.name} still contains fonts. This target expects an outlined PDF.")
    if publisher == "lulu" and any(font.split()[-5] != "yes" for font in fonts):
        raise ValueError(f"{path.name} contains an unembedded font")


def render(interior, paper, output, readme=None, volume=0, prefix="/",
           publisher="kdp", trim="7x10", check_interior_fonts=False, artwork_volume=None,
           binding="paperback"):
    if artwork_volume is None:
        artwork_volume = volume
    if readme is None:
        readme = USERS_README if artwork_volume == 1 else README
    pages = check_interior_trim(interior, trim)
    printed_pages, lengths = cover_layout(pages, publisher, paper, trim, binding)
    if check_interior_fonts:
        check_fonts(interior, publisher)
    width, height = lengths["CoverWidth"], lengths["CoverHeight"]
    settings = "".join(f"\\def\\{name}{{{value:.7f}bp}}\n" for name, value in lengths.items())
    volume_label, subtitle = VOLUME_LABELS[volume]
    settings += (f"\\def\\CoverEdition{{{artwork_volume}}}\n"
                 f"\\def\\CoverPrintedPages{{{printed_pages}}}\n"
                 f"\\def\\CoverVolumeLabel{{{volume_label}}}\n"
                 f"\\def\\CoverSubtitle{{{subtitle}}}\n"
                 f"\\def\\SudocodePrefix{{{prefix}}}\n")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".cover-", dir=output.parent) as temporary:
        work = Path(temporary)
        (work / "cover.tex").write_text(settings + ARTWORK.read_text(encoding="utf-8"), encoding="utf-8")
        (work / "ld-logo.tex").write_bytes(LOGO.read_bytes())
        (work / "paperback-title.tex").write_bytes(TITLE.read_bytes())
        (work / "readme.tex").write_text(readme_tex(readme), encoding="utf-8")
        tex_env = {**SUBPROCESS_ENV, "TEXMFVAR": str(work.resolve() / "texmf-var")}
        # TikZ resolves absolute page positions from the first pass's aux file.
        for _ in range(2):
            run("lualatex", "-interaction=nonstopmode", "-halt-on-error", "cover.tex", cwd=work, env=tex_env)
        candidate = work / "cover.pdf"
        if publisher == "kdp":
            run("gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pdfwrite",
                "-dCompatibilityLevel=1.7", "-dAutoRotatePages=/None", "-dNoOutputFonts",
                "-sColorConversionStrategy=LeaveColorUnchanged", "-sOutputFile=outlined.pdf", "cover.pdf", cwd=work)
            candidate = work / "vectorized.pdf"
            run("qpdf", "--empty", "--pages", work / "outlined.pdf", "1-z", "--",
                "--remove-info", "--remove-metadata", "--deterministic-id", candidate)
        run("qpdf", "--check", candidate)
        info = run("pdfinfo", candidate)
        size = re.search(r"^Page size:\s+([\d.]+) x ([\d.]+) pts", info, re.M)
        if int(run("qpdf", "--show-npages", candidate)) != 1 or not size or any(
            abs(float(actual) - expected) > 0.02 for actual, expected in zip(size.groups(), (width, height))
        ):
            raise ValueError("the cover PDF has unexpected dimensions or page count")
        check_fonts(candidate, publisher)
        if run("pdfimages", "-list", candidate).splitlines()[2:]:
            raise ValueError("the cover PDF contains raster images")
        candidate.replace(output)
    print(f"Built {output} ({width/72:.6f} x {height/72:.3f} in, {printed_pages} pages, {publisher} {binding})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("interior", type=Path)
    parser.add_argument("output", type=Path, nargs="?", help="omit to check the interior trim only")
    parser.add_argument("--publisher", choices=("kdp", "lulu"), default="kdp")
    parser.add_argument("--binding", choices=("paperback", "hardcover"), default="paperback")
    parser.add_argument("--trim", choices=TRIMS, default="7x10")
    parser.add_argument("--paper", choices=PAPER, default="premium-color")
    parser.add_argument("--readme", type=Path, help="override the selected volume's back-cover copy")
    parser.add_argument("--volume", type=int, choices=VOLUME_LABELS, default=0)
    parser.add_argument("--artwork-volume", type=int, choices=VOLUME_LABELS,
                        help="use another volume's cover colors, marks, and back-cover copy")
    parser.add_argument("--prefix", default="/")
    parser.add_argument("--check-interior-fonts", action="store_true")
    args = parser.parse_args()
    if args.publisher == "lulu" and args.trim == "8.25x11":
        parser.error("Lulu offers 7x10 or 8.5x11 but does not offer 8.25x11")
    if args.publisher == "kdp" and args.trim == "8.5x11":
        parser.error("choose 7x10 or 8.25x11 for the KDP edition")
    if not re.fullmatch(r"/[A-Za-z0-9./-]*", args.prefix):
        parser.error("--prefix must be an absolute path containing only letters, digits, periods, hyphens and slashes")
    if args.output is not None and args.interior.resolve() == args.output.resolve():
        parser.error("choose an output path separate from the interior")
    try:
        if args.output is None:
            check_interior_trim(args.interior, args.trim)
        else:
            render(args.interior, args.paper, args.output, args.readme, args.volume, args.prefix,
                   args.publisher, args.trim, args.check_interior_fonts, artwork_volume=args.artwork_volume,
                   binding=args.binding)
    except subprocess.CalledProcessError as error:
        if error.output:
            print(error.output, file=sys.stderr)
        parser.exit(1, f"Sudocode cover: {error}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Sudocode cover: {error}\n")


if __name__ == "__main__":
    main()
