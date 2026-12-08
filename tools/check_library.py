#!/usr/bin/env python3
"""Check that every pack folder follows the library standard (see README, "Adding a pack")."""
import pathlib, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PICTURE = (300, 240)


def png_size(path):
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    front = (ROOT / "README.md").read_text()
    problems, packs = [], []
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name != "tools"):
        packs.append(folder.name)
        said = folder.name + ": "
        if not list(folder.glob("*.pack")):
            problems.append(said + "no .pack file")
        if not (folder / "README.md").is_file():
            problems.append(said + "no README.md manual")
        picture = folder / "picture.png"
        if not picture.is_file():
            problems.append(said + "no picture.png")
        elif png_size(picture) != PICTURE:
            problems.append(said + "picture.png is %r, not %dx%d" % (png_size(picture), *PICTURE))
        if 'src="%s/picture.png"' % folder.name not in front:
            problems.append(said + "its picture is not shown in the front README")
        shots = [s for s in (folder / "images").glob("*.png")] if (folder / "images").is_dir() else []
        if not any('src="%s/images/%s"' % (folder.name, s.name) in front for s in shots):
            problems.append(said + "no screenshot from images/ in the front README")
        for pack in folder.glob("*.pack"):
            if "%s/%s" % (folder.name, pack.name) not in front:
                problems.append(said + "no Download link to %s in the front README" % pack.name)
    for line in problems:
        print("MISSING:", line)
    print("%d packs (%s): %s" % (len(packs), ", ".join(packs), "not in order" if problems else "in order"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
