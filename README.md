# ansulev-openbox-themes

Openbox window decoration themes for the Ansulev Lab workspace — 80 `OB-*` themes
installed to `/usr/share/themes`, selected with `obconf` or by setting
`<theme><name>` in `rc.xml`.

```bash
makepkg -si
```

Conflicts with `archcraft-openbox-themes` — both write the same names under
`/usr/share/themes`.

## Provenance

Collected and repackaged from Arch and AUR sources. These are Openbox `themerc`
ports of existing design systems, so credit belongs to each theme's own upstream
project, not to the collection:

| family | upstream |
|---|---|
| `OB-Arc*` | Arc / Arc-Dark |
| `OB-Adapta*` | Adapta |
| `OB-Nordic*` | Nordic |
| `OB-Dracula*` | Dracula |
| `OB-Catppuccin-*` | Catppuccin |
| `OB-Gruvbox*` | Gruvbox |
| `OB-Everforest*` | Everforest |
| `OB-Kanagawa` | Kanagawa |
| `OB-Tokyonight-*` | Tokyo Night |
| `OB-Orchis-*` | Orchis |
| `OB-Qogir*` | Qogir |
| `OB-Sweet-*` | Sweet |
| `OB-Material-*` | Material Theme |
| `OB-Fluent-*` | Fluent |
| `OB-Juno*` | Juno |
| `OB-Nightfox-*` | Nightfox |

The collection is GPL-3.0 (see `LICENSE`); individual themes carry their own
upstream licences. The previous blanket "Created by" header was inaccurate — one
name over 80 themes drawn from this many separate projects — and was removed
rather than propagated. Per-theme attribution belongs in this table; correct it
as themes are repacked, replaced or added.
