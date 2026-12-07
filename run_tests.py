#!/usr/bin/env python
"""Runs the Django tests. Pass a test label to select a module, class, or method."""

import sys

from manage import main as manage_main


def main() -> None:
    """
    Runs the Django test command with any labels or options from the command line.
    Called by: the script entry point
    """
    sys.argv.insert(1, 'test')
    manage_main()


if __name__ == '__main__':
    main()
