"""Enable `python -m plings ...` as an alternative to the `plings` script."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
