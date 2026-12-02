"""Terminal entry point for Patchvouch."""

import argparse
from importlib.metadata import version


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="patchvouch",
        description="Patchvouch project foundation. Provider workflows are in development.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {version('patchvouch')}"
    )
    parser.parse_args()
    parser.print_help()
