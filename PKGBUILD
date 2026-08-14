# Maintainer: Angel Sulev <angel@ansulev.com>

pkgname=ansulev-openbox-themes
pkgver=1.0
pkgrel=1
pkgdesc="Openbox and labwc window decoration themes — ANSULEV workspace, with 4K variants"
arch=('any')
# NOTE: the remote is still named arch-labwc-themes while this repo holds openbox
# themes. Renaming the repo and this url is one change, tracked in BACKLOG.
url="https://github.com/ansulev/arch-labwc-themes"
license=('GPL3')
makedepends=('python')
provides=('archcraft-openbox-themes')
conflicts=('archcraft-openbox-themes')
options=(!strip !emptydirs)
# Collected and repackaged from Arch and AUR sources. The individual themes derive
# from their own upstream projects — Arc, Adapta, Nordic, Dracula, Catppuccin,
# Gruvbox, Everforest, Kanagawa, Tokyonight, Orchis, Qogir, Sweet, Material,
# Fluent, Juno and others — each under its own licence. OB-Arc-Flat and
# OB-Dracula-Soft are Angel's own.

# The -4K variants are generated here, never stored: openbox theme metrics and XBM
# masks are device pixels, so Xft.dpi scales the titlebar font but leaves padding,
# borders and buttons physically tiny on a 4K panel. Storing them would duplicate
# every theme in git for no gain.

prepare() {
	local _theme
	while read -r _theme; do
		[[ -z "$_theme" || "$_theme" == \#* ]] && continue
		[[ -d "$startdir/$_theme/openbox-3" ]] || { echo "no such theme: $_theme" >&2; return 1; }
		cp -af "$startdir/$_theme" "$srcdir/$_theme"
		python "$startdir"/scale_openbox_theme.py \
			"$startdir/$_theme" "$srcdir/$_theme-4K" --factor 2
		# Fails the build on any mismatched pixel or metric.
		python "$startdir"/scale_openbox_theme.py \
			"$startdir/$_theme" "$srcdir/$_theme-4K" --factor 2 --verify
	done < "$startdir"/themes.list
}

package() {
	local _themesdir="$pkgdir"/usr/share/themes
	install -d "$_themesdir"
	cp -a "$srcdir"/OB-* "$_themesdir"
	find "$_themesdir" -type d -exec chmod 755 {} +
	find "$_themesdir" -type f -exec chmod 644 {} +
}
