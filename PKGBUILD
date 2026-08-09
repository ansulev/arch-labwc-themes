# Maintainer: Angel Sulev <angel@ansulev.com>
# Fork of archcraft-openbox-themes by Aditya Shakya <adi1090x@gmail.com>, GPL-3.0.
# Theme sources are modified from upstream: branding removed, roster trimmed.

pkgname=ansulev-openbox-themes
pkgver=1.0
pkgrel=1
pkgdesc="Openbox window decoration themes — ANSULEV workspace"
arch=('any')
url="https://github.com/ansulev/arch-labwc-themes"
license=('GPL3')
# Same /usr/share/themes namespace as upstream, so the two cannot coexist.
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
