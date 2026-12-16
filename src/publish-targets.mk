publisher-presets := kdp kdp-7x10 kdp-8.25x11 lulu lulu-7x10 lulu-8.25x11 lulu-8.5x11
paperback-targets := $(foreach preset,$(publisher-presets),$(preset) root-$(preset) user-$(preset))
hardcover-targets := kdp-hardcover root-kdp-hardcover user-kdp-hardcover
alpha-interior-targets := alpha-kdp-interior alpha-kdp-interior-vectorized
special-cover-targets := cover-special-vol-2-cover-for-0 cover-special-vol-1-cover-for-1
ebook-targets := ebook root-ebook user-ebook
