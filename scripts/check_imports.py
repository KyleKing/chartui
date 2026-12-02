"""Check that all imports work as expected in the built package."""

from pprint import pprint

import chartui

pprint(vars(chartui))  # ruff:ignore[p-print]
