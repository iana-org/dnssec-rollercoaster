from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("rollercoaster")
except PackageNotFoundError:
    __version__ = "0.0.0"

SLOTS_PER_QUARTER = 9
QUARTER_COUNT = 4
