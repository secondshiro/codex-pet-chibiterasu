#!/usr/bin/env python3
"""Check, unpack, and rebuild Chibiterasu's native RGBA PNG sprite sheets."""

# Adapted from AkaneTokui/codex-pet-amadeus. MIT notice: ./LICENSE
import argparse
import base64
import io
from pathlib import Path

from PIL import Image, PngImagePlugin


CELL_WIDTH, CELL_HEIGHT = 192, 208
COLUMNS = 8
ROWS = (
    ("idle", 6), ("running-right", 8), ("running-left", 8), ("waving", 4),
    ("jumping", 5), ("failed", 8), ("waiting", 6), ("running", 6),
    ("review", 6), ("look-000-157", 8), ("look-180-337", 8),
)
WIDTH = COLUMNS * CELL_WIDTH
PADDING_KEY = "chibiterasu-unused-cell-rgb"


def load_png(path, sizes):
    with Image.open(path) as source:
        if source.format != "PNG" or source.mode != "RGBA" or source.is_animated:
            raise ValueError(f"{path}: expected one RGBA PNG image")
        if source.size not in sizes:
            expected = " or ".join(f"{w}x{h}" for w, h in sizes)
            raise ValueError(f"{path}: expected {expected} pixels, got {source.size}")
        return source.copy()


def check(image):
    alpha = image.getchannel("A")
    nrows = image.height // CELL_HEIGHT
    for row, (name, used) in enumerate(ROWS[:nrows]):
        top = row * CELL_HEIGHT
        for col in range(COLUMNS):
            left = col * CELL_WIDTH
            box = (left, top, left + CELL_WIDTH, top + CELL_HEIGHT)
            bounds = alpha.crop(box).getbbox()
            if col >= used:
                if bounds:
                    raise ValueError(f"{name}, cell {col + 1}: unused cell contains artwork")
                continue
            if bounds is None:
                raise ValueError(f"{name}, cell {col + 1}: expected artwork")
            # A cell can retain a one-step alpha fringe from antialiasing.
            # Keep all pixels when packing. Unused cells must still be empty.
            visible = alpha.crop(box).point(lambda a: 255 if a > 1 else 0).getbbox()
            if not visible:
                raise ValueError(f"{name}, cell {col + 1}: expected visible artwork")
            x1, y1, x2, y2 = visible
            if x1 == 0 or y1 == 0 or x2 == CELL_WIDTH or y2 == CELL_HEIGHT:
                raise ValueError(f"{name}, cell {col + 1}: artwork touches the cell border")


def read_atlas(path):
    image = load_png(path, [(WIDTH, CELL_HEIGHT * n) for n in (9, 11)])
    check(image)
    return image


def encode(image, info=None):
    data = io.BytesIO()
    image.save(data, format="PNG", pnginfo=info, compress_level=7)
    return data.getvalue()


def unpack(image, directory):
    outputs = {}
    for row, (name, used) in enumerate(ROWS[:image.height // CELL_HEIGHT]):
        top = row * CELL_HEIGHT
        width = used * CELL_WIDTH
        strip = image.crop((0, top, width, top + CELL_HEIGHT))
        info = PngImagePlugin.PngInfo()
        if width < WIDTH:
            # A transparent pixel may still carry RGB. Preserve that optional data
            # in the strip's PNG metadata so even unusual sheets round-trip exactly.
            unused = image.crop((width, top, WIDTH, top + CELL_HEIGHT)).convert("RGB")
            if unused.getbbox():
                info.add_text(PADDING_KEY, base64.b64encode(unused.tobytes()).decode("ascii"), zip=True)
        outputs[directory / f"{name}.png"] = encode(strip, info)
    return outputs


def build(directory, nrows):
    atlas = Image.new("RGBA", (WIDTH, CELL_HEIGHT * nrows))
    for row, (name, used) in enumerate(ROWS[:nrows]):
        width = used * CELL_WIDTH
        path = directory / f"{name}.png"
        strip = load_png(path, [(width, CELL_HEIGHT)])
        atlas.paste(strip, (0, row * CELL_HEIGHT))
        padding = strip.info.get(PADDING_KEY)
        if padding is not None:
            expected = (WIDTH - width) * CELL_HEIGHT * 3
            if not expected or not isinstance(padding, str) or len(padding) != 4 * ((expected + 2) // 3):
                raise ValueError(f"{path}: unexpected unused-cell metadata length")
            raw = base64.b64decode(padding, validate=True)
            if len(raw) != expected:
                raise ValueError(f"{path}: invalid unused-cell RGB data")
            unused = Image.frombytes("RGB", (WIDTH - width, CELL_HEIGHT), raw)
            unused.putalpha(0)
            atlas.paste(unused, (width, row * CELL_HEIGHT))
    check(atlas)
    return atlas


def write_new(outputs):
    created = []
    for path in outputs:
        if path.exists() or path.is_symlink():
            raise FileExistsError(f"output already exists: {path}")
    try:
        for path, data in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as destination:
                created.append(path)
                destination.write(data)
    except (OSError, KeyboardInterrupt):
        for path in created:
            path.unlink(missing_ok=True)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    inspect = commands.add_parser("check", help="validate a v1 or v2 atlas")
    inspect.add_argument("atlas", type=Path)
    split = commands.add_parser("unpack", help="extract one full-resolution strip per animation")
    split.add_argument("atlas", type=Path)
    split.add_argument("--out", type=Path, required=True)
    merge = commands.add_parser("build", help="assemble new PNGs from an extracted or edited set")
    merge.add_argument("strips", type=Path)
    merge.add_argument("--v2", type=Path, help="write an 11-row v2 atlas here")
    merge.add_argument("--v1", type=Path, help="write a 9-row v1 atlas here")
    args = parser.parse_args()
    try:
        if args.command == "check":
            atlas = read_atlas(args.atlas)
            print(f"OK: {atlas.width}x{atlas.height}, {atlas.height // CELL_HEIGHT} rows, RGBA")
        elif args.command == "unpack":
            outputs = unpack(read_atlas(args.atlas), args.out)
            write_new(outputs)
            print(f"Wrote {len(outputs)} strips to {args.out}")
        else:
            if not (args.v2 or args.v1):
                parser.error("build requires --v2, --v1, or both")
            if args.v2 and args.v1 and args.v2.resolve() == args.v1.resolve():
                parser.error("--v2 and --v1 must use separate output paths")
            atlas = build(args.strips, 11 if args.v2 else 9)
            outputs = {}
            if args.v2:
                outputs[args.v2] = encode(atlas)
            if args.v1:
                outputs[args.v1] = encode(atlas.crop((0, 0, WIDTH, 9 * CELL_HEIGHT)))
            write_new(outputs)
            for path in outputs:
                print(f"Wrote {path}")
    except (ValueError, OSError, Image.DecompressionBombError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
