# Maintainer: Angel Sulev <angel@ansulev.com>

# Two packages from one build. Install whichever the machine needs — they share
# no file and never conflict, since the 4K themes carry their own names.
#   ansulev-openbox-themes      24 themes at 1x   — 1920x1080 and below
#   ansulev-openbox-themes-4k   the same 24 at 2x — 4K panels
#
# The -4K variants are generated here, never stored. Openbox theme metrics and
# XBM masks are device pixels: Xft.dpi scales the titlebar font but leaves
# padding, borders and buttons physically tiny on a 4K panel. rc.xml font sizes
# must NOT be doubled — the font is already correct.

pkgbase=ansulev-openbox-themes
pkgname=('ansulev-openbox-themes' 'ansulev-openbox-themes-4k')
pkgver=1.1
pkgrel=1
arch=('any')
# NOTE: the remote is still named arch-labwc-themes while this repo holds openbox
# themes. Renaming the repo and this url is one change, tracked in BACKLOG.
url="https://github.com/ansulev/arch-labwc-themes"
license=('GPL3')
makedepends=('python')
options=(!strip !emptydirs)
# Repackaged from Arch and AUR sources. The themes derive from their own upstream
# projects — Arc, Nordic, Dracula, Catppuccin, Gruvbox, Everforest, Kanagawa,
# Tokyonight, Nightfox, Fluent and others — each under its own licence.
# OB-Arc-Flat and OB-Dracula-Soft are Angel's own. OB-Rosepine-Dark-Moon was dropped in 1.1
# with its GTK theme (ansulev-gtk-themes 1.7).

prepare() {
	local _theme
	for _theme in "$startdir"/OB-*/; do
		_theme=$(basename "$_theme")
		[[ -d "$startdir/$_theme/openbox-3" ]] || continue
		# -T and --force keep prepare() re-runnable: makepkg -f reuses $srcdir,
		# and without them a rebuild nests the copy and aborts on the 4K dir.
		cp -aTf "$startdir/$_theme" "$srcdir/$_theme"
		python "$startdir"/scale_openbox_theme.py \
			"$startdir/$_theme" "$srcdir/$_theme-4K" --factor 2 --force
		# Fails the build on any mismatched pixel or metric.
		python "$startdir"/scale_openbox_theme.py \
			"$startdir/$_theme" "$srcdir/$_theme-4K" --factor 2 --verify
	done
}

_install_themes() {
	local _themesdir="$pkgdir"/usr/share/themes
	install -d "$_themesdir"
	cp -a "$@" "$_themesdir"
	find "$_themesdir" -type d -exec chmod 755 {} +
	find "$_themesdir" -type f -exec chmod 644 {} +
}

package_ansulev-openbox-themes() {
	pkgdesc="Openbox and labwc window decoration themes — ANSULEV workspace"
	provides=('archcraft-openbox-themes')
	conflicts=('archcraft-openbox-themes')
	local _t
	for _t in "$srcdir"/OB-*/; do
		[[ "$_t" == *-4K/ ]] && continue
		_install_themes "${_t%/}"
	done
}

package_ansulev-openbox-themes-4k() {
	pkgdesc="Openbox and labwc window decoration themes at 2x — ANSULEV workspace, for 4K panels"
	_install_themes "$srcdir"/OB-*-4K
}
