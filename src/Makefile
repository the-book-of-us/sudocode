.DEFAULT_GOAL := build

PYTHON ?= python3
PANDOC ?= pandoc
LATEXMK ?= latexmk
QPDF ?= qpdf
OPEN ?= xdg-open
IMAGE_TRANSCRIPTS ?= 0
PUBLISH_EBOOK ?= 1
book-release-candidates := \
    $(ROOT)/src/thedynamiclinker/logos-demos/bin/book-release \
    ../../../thedynamiclinker/logos-demos/bin/book-release \
    $(ROOT)/src/logos-demos/logos-demos/bin/book-release \
    ../../logos-demos/bin/book-release
BOOK_RELEASE ?= $(or $(firstword $(wildcard $(book-release-candidates))),logos-demos/bin/book-release)
BOOK_RELEASE_REPO ?= https://github.com/thedynamiclinker/logos-demos.git
KDP_PAPER ?= premium-color
VOLUME ?= 0
PUBLISHER ?= kdp
BINDING ?= paperback
TRIM ?= 7x10
ALPHABETICAL ?= 0
ROOT_VAULT_URL ?= https://github.com/the-book-of-us/sudocode-root.git
USER_VAULT_URL ?= https://github.com/the-book-of-us/sudocode-user.git
ROOT_VAULT := ../mnt/root
USER_VAULT := ../mnt/user

ifeq ($(VOLUME),0)
vault := $(ROOT_VAULT)
prefix := /
edition := --root-volume
print-images := --print-images ../pub/ebook/images.json
subtitle := The Book of Roots
book := sudocode
edition-output := build/short
volume-label := Volume 1: 0
volume-dir :=
else ifeq ($(VOLUME),1)
vault := $(USER_VAULT)
prefix := /usr
edition := --base-vault "$(ROOT_VAULT)"
subtitle := The Book of Users
book := sudocode-usr
edition-output := build/users
volume-label := Volume 10: 1
volume-dir := /usr
else
$(error Unknown VOLUME "$(VOLUME)". Choose 0 for / or 1 for /usr)
endif

include publish-targets.mk

edition-volume = $(if $(filter root-%,$(1)),0,$(if $(filter user-%,$(1)),1,$(VOLUME)))
edition-preset = $(patsubst user-%,%,$(patsubst root-%,%,$(1)))
publisher = $(firstword $(subst -, ,$(call edition-preset,$(1))))
trim = $(or $(word 2,$(subst -, ,$(call edition-preset,$(1)))),7x10)
trim-dir = $(if $(filter 7x10,$(TRIM)),,/$(TRIM))
trim-width = $(word 1,$(subst x, ,$(TRIM)))
trim-height = $(word 2,$(subst x, ,$(TRIM)))
alpha-dir := $(if $(filter 1,$(ALPHABETICAL)),/alpha)
binding-dir := $(if $(filter hardcover,$(BINDING)),/hardcover)

output := $(edition-output)
print-output := $(edition-output)$(alpha-dir)/$(PUBLISHER)/$(TRIM)$(binding-dir)
print-book := sudocode-$(PUBLISHER)
ifeq ($(BUILD_PRINT),1)
output := $(print-output)
edition += $(if $(alpha-dir),--alphabetical)
endif

print-dir := ../pub/$(PUBLISHER)$(volume-dir)$(trim-dir)$(alpha-dir)$(binding-dir)
print-suffix := $(if $(filter kdp,$(PUBLISHER)),-vectorized)
print-source := $(print-output)/$(print-book).pdf
KDP_INTERIOR := ../pub/kdp$(volume-dir)$(alpha-dir)/sudocode-interior-vectorized.pdf
KDP_SOURCE := $(edition-output)$(alpha-dir)/kdp/7x10/sudocode-kdp.pdf
COVER_DEFAULT_OUTPUT = $(if $(filter 0,$(VOLUME)),build,$(edition-output))$(alpha-dir)/sudocode-cover-vectorized.pdf
COVER_OUTPUT ?= $(COVER_DEFAULT_OUTPUT)
# The bare cover target uses the cached default-trim KDP interior if it fits.
COVER_INPUT = $(or $(COVER_INTERIOR),$(shell \
	for interior in "$(KDP_INTERIOR)" "$(KDP_SOURCE)"; do \
		if test -s "$$interior" && $(PYTHON) kdp_cover.py "$$interior" 2>/dev/null; then \
			printf '%s\n' "$$interior"; break; \
		fi; \
	done))
COVER_EDITION = --volume "$(VOLUME)" --prefix "$(prefix)"
COVER_OPTIONS = $(COVER_EDITION) --publisher "$(PUBLISHER)" --binding "$(BINDING)" --trim "$(TRIM)" --paper "$(KDP_PAPER)"
MARKDOWN := markdown+hard_line_breaks-implicit_figures-yaml_metadata_block-raw_tex-simple_tables-multiline_tables-grid_tables-blank_before_header
TRANSCRIPTS := $(if $(filter 1,$(IMAGE_TRANSCRIPTS)),--image-transcripts)

.PHONY: clone pull build build-pdf short short-pdf kdp-interior manuscript short-manuscript story-tex short-story-tex open publish publish-kdp cover clean help
.PHONY: $(paperback-targets) $(hardcover-targets) $(ebook-targets) print-build print-interior print-pair
.PHONY: $(alpha-interior-targets) print-interior-vectorized
.PHONY: $(special-cover-targets) special-cover-interior

$(ebook-targets):
	$(MAKE) VOLUME=$(call edition-volume,$@) ebook-build

$(hardcover-targets):
	$(MAKE) VOLUME=$(call edition-volume,$@) PUBLISHER=kdp BINDING=hardcover TRIM=8.25x11 print-build

$(filter-out %lulu-8.25x11,$(paperback-targets)):
	$(MAKE) VOLUME=$(call edition-volume,$@) PUBLISHER=$(call publisher,$@) TRIM=$(call trim,$@) print-build

$(filter %lulu-8.25x11,$(paperback-targets)):
	@printf '%s\n' 'Lulu does not offer 8.25x11 in paperback. Try $(subst 8.25x11,8.5x11,$@) (US Letter) or $(subst 8.25x11,7x10,$@) (Executive).' >&2
	@exit 1

publish-kdp: kdp

kdp-interior:
	$(MAKE) PUBLISHER=kdp TRIM=7x10 PRINT_STEP=print-interior print-build

$(alpha-interior-targets): alpha-kdp-%:
	$(MAKE) ALPHABETICAL=1 PUBLISHER=kdp TRIM=7x10 PRINT_STEP=print-$* print-build

PRINT_STEP ?= print-pair
dry-run = $(findstring n,$(filter-out --%,$(firstword $(MAKEFLAGS))))
build-lock = $(if $(dry-run),,flock "$(1)")

.PHONY: ebook-build
ebook-build:
	@mkdir -p "$(edition-output)"
	+@$(call build-lock,$(edition-output)/.ebook.lock) $(MAKE) ebook-edition

print-build:
	@mkdir -p "$(print-output)"
	+@$(call build-lock,$(print-output)/.build.lock) $(MAKE) BUILD_PRINT=1 $(PRINT_STEP)

clone pull:
	@mkdir -p ../mnt
	@set -eu; \
	update_vault() { \
	    path=$$1; url=$$2; \
	    if [ ! -e "$$path/.git" ]; then \
	        git clone --branch master -- "$$url" "$$path"; \
	    else \
	        if [ "$$(git -C "$$path" config --local --get remote.origin.url)" != "$$url" ]; then \
	            git -C "$$path" remote set-url origin "$$url"; \
	        fi; \
	        if [ "$@" = pull ]; then git -C "$$path" pull --ff-only origin master; fi; \
	    fi; \
	}; \
	{ flock 9; \
	  update_vault "$(ROOT_VAULT)" "$(ROOT_VAULT_URL)"; \
	  update_vault "$(USER_VAULT)" "$(USER_VAULT_URL)"; \
	} 9>../mnt/.vaults.lock

build: build-pdf
	$(OPEN) "$(book).pdf"

short: short-pdf
	$(OPEN) sudocode-short.pdf

ifeq ($(VOLUME),0)
short-pdf: build-pdf
	@if [ ! -s sudocode-short.pdf ] || [ "$(output)/sudocode.pdf" -nt sudocode-short.pdf ]; then \
		cp "$(output)/sudocode.pdf" sudocode-short.pdf.tmp && \
		mv sudocode-short.pdf.tmp sudocode-short.pdf; \
	fi
short-manuscript: manuscript
short-story-tex: story-tex
else
short-pdf short-manuscript short-story-tex:
	$(MAKE) VOLUME=0 $@
endif

build-pdf print-interior: story-tex
build-pdf: reading-pdf := $(book).pdf
print-interior: book := $(print-book)
print-interior: print-options := \def\SudocodeTrimWidth{$(trim-width)in}\def\SudocodeTrimHeight{$(trim-height)in}
print-interior: print-options += $(if $(filter lulu,$(PUBLISHER)),\def\SudocodeGutter{1.25in})
ifeq ($(BINDING),hardcover)
print-interior: export TEXMFVAR := $(abspath $(print-output)/texmf-var)
print-interior: print-options += \def\SudocodeHardcover{1}
ifeq ($(VOLUME),0)
# Fit the full story under KDP's 550-page limit at the original type size.
ROOT_KDP_BOTTOM_MARGIN ?= .725in
print-interior: print-options += \def\SudocodeBottomMargin{$(ROOT_KDP_BOTTOM_MARGIN)}
endif
endif
# Preserve the proof pagination of the 7 × 10 Book of Roots paperback.
ifeq ($(VOLUME)/$(PUBLISHER)/$(TRIM)/$(ALPHABETICAL),0/kdp/7x10/0)
ROOT_KDP_BOTTOM_MARGIN ?= .788in
print-interior: print-options += \def\SudocodeBottomMargin{$(ROOT_KDP_BOTTOM_MARGIN)}
endif
tex-options = -usepretex='\def\SudocodeBuildDir{$(output)}\def\SudocodeVolume{$(VOLUME)}\def\SudocodeVolumeLabel{$(volume-label)}\def\SudocodePrefix{$(prefix)}$(print-options)'

manuscript: pull
	flock -s ../mnt/.vaults.lock $(PYTHON) assemble.py --vault "$(vault)" --build-dir "$(output)" $(edition) $(TRANSCRIPTS) $(print-images)

story-tex: manuscript
story-tex:
	$(PANDOC) --from="$(MARKDOWN)" \
		--to=latex --top-level-division=chapter --no-highlight \
		--lua-filter=dividers.lua --lua-filter=voices.lua --lua-filter=navigation.lua \
		--lua-filter=code-examples.lua \
		--output="$(output)/story.tex.tmp" "$(output)/story.md"
	@if cmp -s "$(output)/story.tex.tmp" "$(output)/story.tex"; then rm "$(output)/story.tex.tmp"; else mv "$(output)/story.tex.tmp" "$(output)/story.tex"; fi

build-pdf print-interior:
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -outdir="$(output)/latex" -jobname="$(book)" $(tex-options) master.tex
	@if [ ! -s "$(output)/$(book).pdf" ] || [ "$(output)/latex/$(book).pdf" -nt "$(output)/$(book).pdf" ]; then \
		$(QPDF) --check "$(output)/latex/$(book).pdf" && \
		cp "$(output)/latex/$(book).pdf" "$(output)/$(book).pdf.tmp" && \
		mv "$(output)/$(book).pdf.tmp" "$(output)/$(book).pdf"; \
	fi
	@if [ -n "$(reading-pdf)" ] && { [ ! -s "$(reading-pdf)" ] || [ "$(output)/$(book).pdf" -nt "$(reading-pdf)" ]; }; then \
		cp "$(output)/$(book).pdf" "$(reading-pdf).tmp" && \
		mv "$(reading-pdf).tmp" "$(reading-pdf)"; \
	fi

print-interior-vectorized: print-interior $(BOOK_RELEASE)
	"$(BOOK_RELEASE)" vectorize "$(print-source)" "$(print-output)/$(print-book)-vectorized.pdf"

open: build

logos-demos/bin/book-release:
	@mkdir -p build
	@set -eu; \
	{ flock 9; \
	  if [ ! -x "$@" ]; then \
	    if [ -d logos-demos ]; then \
	      git -C logos-demos pull --ff-only; \
	    else \
	      git clone --depth 1 --branch master -- "$(BOOK_RELEASE_REPO)" logos-demos; \
	    fi; \
	  fi; \
	  test -x "$@"; \
	} 9>build/.book-release.lock

include ebook.mk

.SECONDEXPANSION:
cover: pull $$(if $$(COVER_INPUT),,kdp-interior)
	flock -s ../mnt/.vaults.lock $(PYTHON) kdp_cover.py "$(or $(COVER_INPUT),$(KDP_SOURCE))" "$(COVER_OUTPUT)" $(COVER_EDITION) --paper "$(KDP_PAPER)"

$(special-cover-targets): private KDP_INTERIOR := ../pub/kdp/sudocode-interior-vectorized.pdf
$(special-cover-targets): private KDP_SOURCE := build/short/kdp/7x10/sudocode-kdp.pdf
$(special-cover-targets): private COVER_DEFAULT_OUTPUT = build/$@-vectorized.pdf
cover-special-vol-2-cover-for-0: private COVER_EDITION := --volume 1 --prefix /usr
cover-special-vol-1-cover-for-1: private COVER_EDITION := --volume 0 --artwork-volume 1
$(special-cover-targets): $$(if $$(COVER_INPUT),,special-cover-interior)
	$(PYTHON) kdp_cover.py "$(or $(COVER_INPUT),$(KDP_SOURCE))" "$(COVER_OUTPUT)" $(COVER_EDITION) --paper "$(KDP_PAPER)"

special-cover-interior:
	$(MAKE) VOLUME=0 kdp-interior

print-pair: pull $(if $(COVER_INTERIOR),,print-interior $(if $(filter kdp,$(PUBLISHER)),$(BOOK_RELEASE)))
	@set -eu; \
	mkdir -p "$(print-dir)"; \
	stage=$$(mktemp -d "$(print-dir)/.publish.XXXXXX"); \
	trap 'rm -r -- "$$stage"' EXIT; \
	interior="$$stage/sudocode-interior$(print-suffix).pdf"; \
	if [ -n "$(COVER_INTERIOR)" ]; then \
		source="$(COVER_INTERIOR)"; \
	else \
		source="$(print-source)"; \
	fi; \
	if [ "$(PUBLISHER)" = kdp ] && [ -z "$(COVER_INTERIOR)" ]; then \
		if [ "$(BINDING)" = hardcover ]; then \
			$(PYTHON) print_images.py "$$source" "$$stage/print.pdf"; \
			source="$$stage/print.pdf"; \
		fi; \
		"$(BOOK_RELEASE)" vectorize "$$source" "$$interior"; \
	else \
		cp -- "$$source" "$$interior"; \
		$(QPDF) --check "$$interior"; \
	fi; \
	flock -s ../mnt/.vaults.lock $(PYTHON) kdp_cover.py "$$interior" "$$stage/sudocode-cover$(print-suffix).pdf" $(COVER_OPTIONS) --check-interior-fonts; \
	mv -f -- "$$stage"/sudocode-*.pdf "$(print-dir)/"; \
	printf '%s\n' "$(print-dir)/sudocode-interior$(print-suffix).pdf" "$(print-dir)/sudocode-cover$(print-suffix).pdf"

publish: build-pdf $(BOOK_RELEASE) $(if $(filter 0,$(VOLUME)),publish-kdp)
	@set -eu; \
	mkdir -p ../runtime; \
	stage=$$(mktemp -d ../runtime/.publish.XXXXXX); \
	trap 'rm -r -- "$$stage"' EXIT; \
	"$(BOOK_RELEASE)" vectorize "$(book).pdf" "$$stage/$(book)-vectorized.pdf"; \
	if [ "$(PUBLISH_EBOOK)" = 1 ]; then \
		$(call release-ebook,$(output),$$stage/$(book).epub); \
	fi; \
	( flock 9; mv -f -- "$$stage"/* ../runtime/ ) 9>../runtime/.publish.lock

clean:
	rm -rf build

help:
	@printf '%s\n' 'make [clone | pull | build | open | short | publish | cover | clean | install | develop | uninstall]'
	@printf '%s\n' 'VOLUME=0 builds / (default). VOLUME=1 builds The Book of Users additions.' \
		'make kdp        (paperback interior and cover with outlined fonts)' \
		'make kdp-hardcover  (8.25 × 11 premium color interior and case laminate cover)' \
		'make lulu       (paperback interior and cover with embedded fonts)' \
		'make ebook      (validated EPUB)' \
		'Add root- or user- to select a volume explicitly.' \
		'KDP trims: -7x10 (default) or -8.25x11. Lulu trims: -7x10 (default) or -8.5x11.' \
		'make cover COVER_INTERIOR=path/to/interior.pdf  (render a wrap for a finished interior)'
	@printf '%s\n' 'make cover-special-vol-2-cover-for-0  (Users cover sized to the Roots interior)' \
		'make cover-special-vol-1-cover-for-1  (blue Roots cover with past-tense copy)'
	@printf '%s\n' 'make alpha-kdp-interior  (alphabetical 7x10 interior with embedded fonts)' \
		'make alpha-kdp-interior-vectorized  (alphabetical 7x10 interior with outlined fonts)'
	@printf '%s\n' 'make IMAGE_TRANSCRIPTS=1  (show draft OCR/ASCII alongside images)'

-include dictionary.mk
