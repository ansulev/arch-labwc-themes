#!/usr/bin/env python3
"""Scale an openbox/labwc theme by an integer factor, for HiDPI panels.

Openbox theme metrics (padding, borders, menu overlap) and the XBM button masks
are device pixels: Xft.dpi does not touch them, so on a 4K panel they stay
physically tiny while text scales correctly. This produces a <Theme>-4K twin
with those pixel values multiplied, leaving fonts alone.

XBM rows are padded to a byte boundary and upstream leaves those spare bits set
to 1; this writes them as 0. Readers only consume width x height pixels, so the
mask is unchanged -- but it means output is not byte-identical to input at
--factor 1. Use --verify, which compares pixels, not bytes.

Stdlib only — run with the system interpreter, no venv.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

# Only these themerc keys are pixel metrics. Everything else (colours, fonts,
# justify, bg types) is copied verbatim — an allowlist, so a new key in an
# upstream theme is passed through untouched rather than silently mangled.
SCALE_KEYS = frozenset(
    {
        "padding.width",
        "padding.height",
        "window.client.padding.width",
        "window.client.padding.height",
        "window.handle.width",
        "border.width",
        "osd.border.width",
        "menu.border.width",
        "menu.overlap.x",
        "menu.overlap.y",
        "menu.separator.width",
        "menu.separator.padding.width",
        "menu.separator.padding.height",
    }
)

XBM_DEFINE = re.compile(r"#define\s+(\w+?)_(width|height)\s+(\d+)")
XBM_BYTES = re.compile(r"0x([0-9a-fA-F]{2})")
THEMERC_LINE = re.compile(r"^(\s*)([\w.*]+)\s*:\s*(-?\d+)\s*$")


def parse_xbm(text: str) -> tuple[str, int, int, list[int]]:
    """Return (identifier, width, height, packed bytes) from XBM source."""
    dims: dict[str, int] = {}
    name = ""
    for ident, axis, value in XBM_DEFINE.findall(text):
        name = ident
        dims[axis] = int(value)
    if not name or "width" not in dims or "height" not in dims:
        raise ValueError("missing #define <name>_width/_height")
    body = text[text.index("{") + 1 : text.rindex("}")]
    data = [int(b, 16) for b in XBM_BYTES.findall(body)]
    expected = ((dims["width"] + 7) // 8) * dims["height"]
    if len(data) != expected:
        raise ValueError(f"{name}: got {len(data)} bytes, expected {expected}")
    return name, dims["width"], dims["height"], data


def unpack(data: list[int], width: int, height: int) -> list[list[int]]:
    """Expand packed XBM bytes into a row-major bit matrix (LSB-first)."""
    stride = (width + 7) // 8
    return [
        [(data[y * stride + x // 8] >> (x % 8)) & 1 for x in range(width)]
        for y in range(height)
    ]


def pack(matrix: list[list[int]]) -> list[int]:
    """Collapse a bit matrix back into packed XBM bytes (LSB-first)."""
    height = len(matrix)
    width = len(matrix[0]) if height else 0
    stride = (width + 7) // 8
    data = [0] * (stride * height)
    for y, row in enumerate(matrix):
        for x, bit in enumerate(row):
            if bit:
                data[y * stride + x // 8] |= 1 << (x % 8)
    return data


def scale_matrix(matrix: list[list[int]], factor: int) -> list[list[int]]:
    """Nearest-neighbour pixel replication — keeps masks exactly 1-bit."""
    return [[bit for bit in row for _ in range(factor)] for row in matrix for _ in range(factor)]


def render_xbm(name: str, width: int, height: int, data: list[int]) -> str:
    """Emit XBM source in the same shape openbox themes ship (12 bytes/line)."""
    lines = [
        f"#define {name}_width  {width}",
        f"#define {name}_height {height}",
        f"static unsigned char {name}_bits[] = {{",
    ]
    chunks = [data[i : i + 12] for i in range(0, len(data), 12)]
    body = [" " + ",".join(f"0x{b:02x}" for b in chunk) for chunk in chunks]
    return "\n".join(lines) + "\n" + ",\n".join(body) + "};\n"


def scale_xbm(text: str, factor: int) -> str:
    name, width, height, data = parse_xbm(text)
    matrix = scale_matrix(unpack(data, width, height), factor)
    return render_xbm(name, width * factor, height * factor, pack(matrix))


def scale_themerc(text: str, factor: int) -> tuple[str, int]:
    """Multiply allowlisted pixel keys; return (new text, keys changed)."""
    out: list[str] = []
    changed = 0
    for line in text.splitlines():
        match = THEMERC_LINE.match(line)
        if match and match.group(2) in SCALE_KEYS:
            indent, key, value = match.groups()
            out.append(f"{indent}{key}: {int(value) * factor}")
            changed += 1
        else:
            out.append(line)
    return "\n".join(out) + "\n", changed


def scale_theme(src: Path, dst: Path, factor: int, force: bool) -> None:
    """Write dst/openbox-3 as a factor-scaled copy of src/openbox-3."""
    src_ob = src / "openbox-3"
    if not src_ob.is_dir():
        raise SystemExit(f"{src_ob} does not exist")
    dst_ob = dst / "openbox-3"
    if dst_ob.exists() and not force:
        raise SystemExit(f"{dst_ob} exists — pass --force to replace")
    dst_ob.mkdir(parents=True, exist_ok=True)

    masks = 0
    keys = 0
    for entry in sorted(src_ob.iterdir()):
        if not entry.is_file():
            continue
        target = dst_ob / entry.name
        if entry.suffix == ".xbm":
            target.write_text(scale_xbm(entry.read_text(), factor))
            masks += 1
        elif entry.name == "themerc":
            text, keys = scale_themerc(entry.read_text(), factor)
            target.write_text(text)
        else:
            shutil.copy2(entry, target)
    print(f"{dst.name}: {keys} metrics x{factor}, {masks} masks x{factor}")


def verify_masks(src: Path, dst: Path, factor: int) -> int:
    """Check every dst mask is src replicated factor-fold. Returns failures."""
    failures = 0
    for entry in sorted((src / "openbox-3").iterdir()):
        if entry.suffix != ".xbm":
            continue
        target = dst / "openbox-3" / entry.name
        if not target.is_file():
            print(f"  MISSING  {entry.name}")
            failures += 1
            continue
        _, sw, sh, sdata = parse_xbm(entry.read_text())
        _, dw, dh, ddata = parse_xbm(target.read_text())
        if (dw, dh) != (sw * factor, sh * factor):
            print(f"  DIM      {entry.name}: {dw}x{dh} != {sw * factor}x{sh * factor}")
            failures += 1
            continue
        smat = unpack(sdata, sw, sh)
        dmat = unpack(ddata, dw, dh)
        bad = sum(
            1
            for y in range(dh)
            for x in range(dw)
            if dmat[y][x] != smat[y // factor][x // factor]
        )
        if bad:
            print(f"  PIXELS   {entry.name}: {bad} of {dw * dh} wrong")
            failures += 1
    return failures


def verify_metrics(src: Path, dst: Path, factor: int) -> int:
    """Check every scaled themerc key is exactly factor times the source."""
    def metrics(path: Path) -> dict[str, int]:
        found = {}
        for line in path.read_text().splitlines():
            match = THEMERC_LINE.match(line)
            if match and match.group(2) in SCALE_KEYS:
                found[match.group(2)] = int(match.group(3))
        return found

    source = metrics(src / "openbox-3" / "themerc")
    scaled = metrics(dst / "openbox-3" / "themerc")
    failures = 0
    for key, value in source.items():
        if scaled.get(key) != value * factor:
            print(f"  METRIC   {key}: {scaled.get(key)} != {value * factor}")
            failures += 1
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path, help="source theme dir (holds openbox-3/)")
    parser.add_argument("dst", type=Path, help="destination theme dir to create")
    parser.add_argument("--factor", type=int, default=2, help="integer scale (default 2)")
    parser.add_argument("--force", action="store_true", help="replace an existing dst")
    parser.add_argument(
        "--verify",
        action="store_true",
        help="compare an existing dst against src pixel-wise instead of writing",
    )
    args = parser.parse_args()
    if args.factor < 1:
        raise SystemExit("--factor must be >= 1")
    if args.verify:
        print(f"verify {args.dst.name} == {args.src.name} x{args.factor}")
        failures = verify_masks(args.src, args.dst, args.factor)
        failures += verify_metrics(args.src, args.dst, args.factor)
        print("  OK" if not failures else f"  FAILED ({failures})")
        return 1 if failures else 0
    scale_theme(args.src, args.dst, args.factor, args.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
