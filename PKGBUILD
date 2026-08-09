# Maintainer: Angel Sulev <angel@ansulev.com>

pkgname=ansulev-openbox-themes
pkgver=1.0
pkgrel=1
pkgdesc="Openbox window decoration themes — ANSULEV workspace"
arch=('any')
url="https://github.com/ansulev/arch-labwc-themes"
license=('GPL3')
# Collected and repackaged from Arch and AUR sources. The individual themes derive
# from their own upstream projects — Arc, Adapta, Nordic, Dracula, Catppuccin,
# Gruvbox, Everforest, Kanagawa, Tokyonight, Orchis, Qogir, Sweet, Material,
# Fluent, Juno and others — each under its own licence, credited per theme in
# THEMES.md rather than by a blanket authorship line.
provides=('archcraft-openbox-themes')
conflicts=('archcraft-openbox-themes')
options=(!strip !emptydirs)

prepare() {
	cp -af ../OB-* "$srcdir"
}

package() {
	local _themesdir="$pkgdir"/usr/share/themes
	mkdir -p "$_themesdir"
	cp -r "$srcdir"/* "$_themesdir"
}
