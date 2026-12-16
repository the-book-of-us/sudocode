# PDF build

Run `make` or `make pdf` from the publication repository to build and open
`src/sudocode.pdf` for The Book of Roots (`/`). Run `make VOLUME=1` for The Book
of Users (`/usr`), which builds and opens `src/sudocode-usr.pdf`. Use
`make build-pdf` to build without a viewer. Run `make clean` to clear `src/build`.

Run `make short` to build and open The Book of Roots as `src/sudocode-short.pdf`.
It follows the manuscript's handoffs from the README through lost+found and
`/etc/group` to `/root/bin/sleep`. From there, the Gotos lead through
`/bin/reboot` and end at the creation shell, `/boot/this/book/userspace/א.sh`.
The closing Goto leads to Book Two. The printed
`/bin/bashbug` and `/bin/atbash` pages sit just before reboot and can be
opened by pathname.
To assemble only the earlier route through sleep, run
`python3 src/assemble.py --short`.

The build fetches `the-book-of-us/sudocode-root` into `mnt/root` and
`the-book-of-us/sudocode-user` into `mnt/user`. Run `make clone` to set up
both mounts, or `make pull` to clone and fast-forward them. All book builds
run `make pull` before reading the vaults. Set `ROOT_VAULT_URL` and
`USER_VAULT_URL` to select alternate origins for the mounts.

## Release targets

| Format | The Book of Roots | The Book of Users |
| --- | --- | --- |
| KDP paperback | `make kdp` or `make root-kdp` | `make user-kdp` |
| KDP hardcover | `make kdp-hardcover` or `make root-kdp-hardcover` | `make user-kdp-hardcover` |
| Lulu paperback | `make lulu` or `make root-lulu` | `make user-lulu` |
| EPUB | `make ebook` or `make root-ebook` | `make user-ebook` |

The paperback targets default to 7 × 10 inches. Append `-7x10` to specify it
explicitly. Append `-8.25x11` for a custom KDP paperback, or `-8.5x11` for Lulu
US Letter. Lulu's standard paperback sizes omit 8.25 × 11 inches. The
`lulu-8.25x11` variant reports the size limit.
[Lulu Book Creation Guide](https://assets.lulu.com/media/guides/en/lulu-book-creation-guide.pdf#page=11)

KDP writes `sudocode-interior-vectorized.pdf` and `sudocode-cover-vectorized.pdf`
to `pub/kdp/` and outlines the fonts in both. Lulu writes
`sudocode-interior.pdf` and `sudocode-cover.pdf` to `pub/lulu/` with embedded
fonts. Users outputs go under `usr/` within each publisher's directory. A
larger trim adds a directory named by its dimensions, such as
`pub/kdp/usr/8.25x11/`. The EPUBs go to `runtime/sudocode.epub` and
`runtime/sudocode-usr.epub`.

The KDP hardcover uses premium color on white paper, no bleed and an
8.25 × 11 inch trim. Its PDFs go in the trim's `hardcover/` directory.
The build measures each figure at its printed size, flattens transparency
against white and resamples images below 300 ppi. For more detail, replace a
low-resolution original in the vault or choose a higher-resolution print image
in the manifest. The original files stay untouched.

The printed page count determines the spine. Compare the wrap with the
[KDP calculator](https://kdp.amazon.com/en_US/cover-templates) when changing
the stock or format. If the manuscript grows past 550 pages, revisit the
layout. `ROOT_KDP_BOTTOM_MARGIN` sets the bottom margin of the body text.

The paperbacks use no-bleed interiors with inset title-page artwork. Each
full-wrap cover has a ⅛-inch bleed and a spine sized for its printer and the
finished interior. KDP defaults to `KDP_PAPER=premium-color`. Choose
`standard-color`, `white`, or `cream` to match the print setup.

Pass `COVER_INTERIOR=/path/to/interior.pdf` to package an existing interior.
Use an outlined interior for KDP. `make cover` builds a standalone KDP wrap.
Pass `COVER_OUTPUT` to set the destination. The shared cover artwork is in
`pub/covers/sudocode.tex`.

The release targets locate LD's shared [Logos Demos publishing tools](https://github.com/thedynamiclinker/logos-demos)
or fetch a shallow checkout into `src/logos-demos`. Set `BOOK_RELEASE` to use
another copy. Outlining uses Ghostscript and Poppler, and EPUB builds use EPUBCheck.

## Volume 1 figures

`pub/ebook/images.json` maps vault-relative image paths to EPUB variants.
For an individual image, set `"use"` to an available `"resize"`, `"ocr"`, `"comic"`
or `"contrast"` entry. The paths for those entries are relative to the
manifest. Choose `"original"` to use the vault art with the standard EPUB
image encoding. Images without a selection use the compact screen encoding.
The compact EPUB encodes large, opaque comic PNGs as full-resolution JPEGs
with full chroma sampling.
`make root-ebook` uses these choices. For a comparison with the original art
throughout, use `make root-ebook EBOOK_IMAGES=original`.
A `"print"` entry selects artwork for the print edition using a path relative
to the same manifest.

## Manuscript and toolchain

The build uses Git, flock, Python 3, Pandoc, LuaLaTeX with latexmk, ImageMagick,
and qpdf.
The cover uses the TikZ and adjustbox LaTeX packages.
Edit the manuscripts in the vault repositories. The Book of Roots opens with the
full root README and follows the reading order. The Book of Users prints Markdown
notes whose paths are present in The Book of Users and absent from The Book of
Roots. These additions can live under `/usr`, `/etc`, or any other directory. The
book uses case-insensitive pathname order and includes a pathname index.
Merge the roots vault's `master` into the users vault to carry shared edits
forward. The users manuscript can also refer to shared notes and media.
Keep unpublished fragments in the Users vault under `var/yamr/`. The regular
Users build leaves these files in the vault for later editing. Mark any new
redactor prose with `<span class="sudocode-redactor">…</span>` to render it
in blue in the PDF, EPUB, and vault preview.

Both editions use red file titles, blue sections, and black subsections. The
file index links directly to full pathnames. DejaVu Sans Mono is bundled for
terminal text.
The short `/sys/devices` files can share a print page. Adjust
`ROOT_KDP_BOTTOM_MARGIN` to tune the 7 × 10 KDP Book of Roots pagination.
Wiki links jump to files and headings within the volume. Narrative jumps display the full
destination as `Goto: /path/name` or `Return: /path/name` for a previously visited file,
with `#Heading` when the jump targets a heading.
`assemble.py` adds that line for narrative handoffs conveyed by prose links or
the old reading order.

EPUB uses ordinary horizontal rules for narrative dividers. In print, the three
marks count `000` through `111`, then cycle back to `000`. Black is zero and red is one.
Volume 2 is planned to switch the divider count to base 3 when @2 (Software
2.0) enters the story, with black for zero, red for one, and blue for two.

The build preserves meaningful single newlines in the manuscript. Centered
figures respect the available width and height and honor numeric Obsidian
width hints. When adding draft OCR or ASCII art, keep the original image
embed and put the draft after it inside a standalone `%% book-image-transcript`
comment closed with `%%` on its own line. Use a Markdown quote or a fenced
`text` block inside. Run `make IMAGE_TRANSCRIPTS=1` to print the drafts
alongside the original images. Run plain `make` to return to image-only
output, or use `OPEN=true` with either command to build without a viewer.

For Obsidian Publish, open the corresponding authoring vault and select its
site from **Publish changes**. Start the selection with the vault's root
`README.md`. Use **Add linked** to select the notes one link away from the
current selection. Repeat for deeper links and review the selection before
publishing. Include `publish.css` to use the vault's Publish stylesheet.
