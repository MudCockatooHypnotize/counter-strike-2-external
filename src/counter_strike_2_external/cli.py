"""Command line for the sample presets."""

import argparse
from .presets import PRESETS, get, names


def main(argv=None):
    parser = argparse.ArgumentParser(description='Sample presets for Counter-Strike 2, build pf7u-71f2b9.')
    parser.add_argument("--list", action="store_true", help="print preset names")
    parser.add_argument("--show", metavar="NAME", help="print one preset")
    args = parser.parse_args(argv)
    if args.show:
        print(get(args.show))
        return 0
    for name in names():
        print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# xnaz-a61b
# 9uxy44
