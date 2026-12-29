#!/usr/bin/env python3
"""Print a blank one-page paper-reading note scaffold."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Generate a paper-reading note scaffold.")
    parser.add_argument("--title", default="未命名论文", help="Paper title")
    parser.add_argument("--purpose", default="重建问题、机制、证据与可迁移结论", help="Reading goal")
    args = parser.parse_args()

    template_path = Path(__file__).resolve().parents[1] / "assets" / "example_asset.txt"
    text = template_path.read_text(encoding="utf-8")
    text = text.replace("{{TITLE}}", args.title).replace("{{PURPOSE}}", args.purpose)
    print(text)


if __name__ == "__main__":
    main()
