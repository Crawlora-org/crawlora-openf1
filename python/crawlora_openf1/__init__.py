"""Typed OpenF1 client for the Crawlora hosted API."""

from .platform import OpenF1Client, AsyncOpenF1Client
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = OpenF1Client
AsyncClient = AsyncOpenF1Client
__version__ = '0.1.0'
DISPLAY_NAME = 'OpenF1'
PLATFORM = 'openf1'
CONTRACT_REVISION = 'sha256:30f0e39bc89996e9395d0ab1c7ff30e78c9ad58238d825edaac7e7abaabeb0b2'

__all__ = [
    "OpenF1Client", "AsyncOpenF1Client", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
