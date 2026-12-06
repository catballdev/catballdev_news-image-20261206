#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261206 submission.

Copies the pre-rendered deterministic front page image ``entry.png`` from the
repository root into the directory specified by ``MAKEFUN_OUTPUT_DIR``
(defaulting to ``/output``) with ``0644`` permissions. Uses only the Python
standard library and performs no network requests.
"""

import argparse
import os
import shutil


def main():
    """Parse CLI arguments and write ``entry.png`` into the output directory."""
    parser = argparse.ArgumentParser(
        description="Write the news-image-20261206 front page image to the output directory."
    )
    parser.parse_args()

    # Resolve target output directory from MAKEFUN_OUTPUT_DIR (defaults to /output).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Locate the repository-bundled entry.png next to this script.
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")

    # Copy deterministically and enforce 0644 file permissions on the output artifact.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
