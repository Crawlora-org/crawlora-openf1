from .platform import OpenF1Client as OpenF1Client
from .platform import AsyncOpenF1Client as AsyncOpenF1Client
Client = OpenF1Client
AsyncClient = AsyncOpenF1Client
from .client import CrawloraClientError as CrawloraClientError, CrawloraError as CrawloraError, CrawloraNetworkError as CrawloraNetworkError, CrawloraServerError as CrawloraServerError
from .operations import OPERATION_COUNT as OPERATION_COUNT, OPERATION_IDS as OPERATION_IDS, PLATFORM as PLATFORM
__version__: str
DISPLAY_NAME: str
CONTRACT_REVISION: str
__all__ = ['OpenF1Client', 'AsyncOpenF1Client', 'Client', 'AsyncClient', 'CrawloraError', 'CrawloraClientError', 'CrawloraServerError', 'CrawloraNetworkError', 'DISPLAY_NAME', 'PLATFORM', 'CONTRACT_REVISION', 'OPERATION_COUNT', 'OPERATION_IDS', '__version__']
