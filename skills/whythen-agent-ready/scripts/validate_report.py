"""Validate the canonical v0.5 assessment with the bundled schema and invariants."""
import argparse
from standard_report import load, validate
if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("assessment")
    args=p.parse_args()
    try: validate(load(args.assessment))
    except (ValueError,KeyError,TypeError,OSError) as exc: p.error(str(exc))
    print("Validated canonical assessment")
