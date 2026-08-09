# ansulev-openbox-themes

Openbox window decoration themes for the ANSULEV workspace — 80 `OB-*` themes
installed to `/usr/share/themes`, selected with `obconf` or by setting
`<theme><name>` in `rc.xml`.

Fork of [archcraft-openbox-themes](https://github.com/archcraft-os/archcraft-openbox-themes)
by Aditya Shakya, GPL-3.0. Modified: branding removed, packaging rewritten. The
authorship line in each `themerc` header is upstream's and stays.

```bash
makepkg -si          # builds and installs ansulev-openbox-themes
```

Conflicts with the upstream package — both write the same names under
`/usr/share/themes`.
