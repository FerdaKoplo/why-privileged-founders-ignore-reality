"""Command-line interface for classifying dummy founder-chat JSON files."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from reality_drift.classifier import RealityDriftClassifier
from reality_drift.io import load_thread_json, report_to_json


def main(argv: Sequence[str] | None = None) -> int:
    """Parse CLI arguments, classify dummy chat JSON, and print report JSON."""
    parser = argparse.ArgumentParser(
        prog="reality_drift",
        description="Classify a synthetic/dummy founder chat JSON thread.",
    )
    parser.add_argument("json_path", help="Path to the dummy founder-chat JSON file.")
    args = parser.parse_args(argv)

    thread = load_thread_json(args.json_path)
    report = RealityDriftClassifier().classify(thread)
    print(report_to_json(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
