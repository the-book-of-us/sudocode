.DEFAULT_GOAL := build

include src/publish-targets.mk

targets := clone pull build build-pdf open short short-pdf $(ebook-targets) clean help install develop uninstall manuscript short-manuscript story-tex short-story-tex
print-targets := cover $(special-cover-targets) publish publish-kdp kdp-interior $(paperback-targets) $(hardcover-targets) $(alpha-interior-targets)
cover-path = $(if $($(1)),$(1)="$(if $(filter /%,$($(1))),,$(CURDIR)/)$($(1))")

.PHONY: $(targets) $(print-targets) pdf open-pdf
$(targets):
	$(MAKE) -C src $@

$(print-targets):
	$(MAKE) -C src $@ $(call cover-path,COVER_INTERIOR) $(call cover-path,COVER_OUTPUT)

pdf open-pdf: open


.PHONY: db
db: ; @cat -- README.md
