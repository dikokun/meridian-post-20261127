"""make.fun entrypoint for news-image-20261127.

The entry image (entry.png, rendered by build.py from slate.py and
scenes.py) is committed in this repository. At grade time this program
copies it to the harness output directory, byte for byte.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SOURCE):
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Copy via a temp file in the same directory, then rename, so a
    # re-run can never leave a half-written image behind; verify the
    # bytes that landed match the committed entry exactly.
    tmp = dest + ".tmp"
    shutil.copyfile(SOURCE, tmp)
    os.replace(tmp, dest)
    with open(SOURCE, "rb") as fh:
        want = fh.read()
    with open(dest, "rb") as fh:
        got = fh.read()
    if got != want:
        print("copied image does not match entry.png", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
