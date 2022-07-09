"""Top level package for CipherPilot."""

from importlib.metadata import version

__all__ = ["run_cli", "CipherPlan", "FlightCatalog"]

try:
    __version__ = version("cipherpilot")
except Exception:  # version is only known after installation
    __version__ = "0.0.1"

from .cli import run_cli
from .core import CipherPlan, FlightCatalog
