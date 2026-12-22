"""Kitchen Perfumery entry.

Copies the stored inspired-by J'adore recipe (recipe.txt, kept beside
this file) into $MAKEFUN_OUTPUT_DIR/entry.txt for the judge. Stdlib
only, no network, works on a read-only filesystem.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "recipe.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    # Read/write copy (not copyfile metadata) so a read-only source
    # tree and a fresh output directory both work in the sandbox.
    with open(src, "rb") as f:
        data = f.read()
    assert 1 <= len(data.decode("utf-8")) <= 900
    with open(dst, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
