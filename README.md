# Sudocode

This repository builds the Sudocode books as reading PDFs, KDP hardcovers,
KDP and Lulu paperbacks, and EPUBs. The manuscripts live in two Obsidian vaults in
The Book of Us.

| Edition | Prefix | Vault | Preview |
| --- | --- | --- | --- |
| Volume 1: 0 | `/` | [The Book of Roots](https://github.com/the-book-of-us/sudocode-root) | `make` |
| Volume 10: 1 | `/usr` | [The Book of Users](https://github.com/the-book-of-us/sudocode-user) | `make VOLUME=1` |

The Book of Roots follows the root story through `/root/bin/sleep`, reboots, and
ends at the creation shell under `/boot/this`. The second volume prints additions
from The Book of Users anywhere in the filesystem.

Run `make kdp`, `make lulu`, or `make ebook` to release The Book of Roots. Use
the `root-` or `user-` prefix to choose a volume explicitly. The paperback
targets default to 7 × 10 inches.

Run `make kdp-hardcover` for the 8.25 × 11 inch premium color Book of Roots.
The finished interior and case laminate cover go in `pub/kdp/8.25x11/hardcover/`.

Clone `https://github.com/the-book-of-us/sudocode.git` and run `make build-pdf`.
The build fetches both private vaults into `mnt/root` and `mnt/user` using your
Git credentials. Run `make clone` to set up the mounts or `make pull` to
fast-forward them without building.
Edit the manuscripts in separate vault checkouts and open those checkouts in
Obsidian to publish them.

See [the build guide](src/BUILD.md) for output paths, release targets, and
dependencies.
