#!/usr/bin/env python3
"""Run all finite checks and emit a deterministic JSON result."""
import json
from pathlib import Path
import sys
import unittest

from verify_flag_codes import run


def main() -> int:
    if not __debug__:
        raise SystemExit("Run this verifier without Python's -O option.")
    start_dir = str(Path(__file__).resolve().parent)
    suite = unittest.defaultTestLoader.discover(start_dir, pattern="test_*.py")
    outcome = unittest.TextTestRunner(verbosity=2, stream=sys.stderr).run(suite)
    if not outcome.wasSuccessful():
        return 1
    result = run()
    result["regression_tests"] = outcome.testsRun
    result["regression_status"] = "passed"
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
