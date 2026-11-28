"""Typed MLB client for the Crawlora hosted API."""

from .platform import MLBClient, AsyncMLBClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MLBClient
AsyncClient = AsyncMLBClient
__version__ = '0.1.0'
DISPLAY_NAME = 'MLB'
PLATFORM = 'mlb'
CONTRACT_REVISION = 'sha256:116cfa4b90f943dd7fbb17babe0207a96736f523debd05025905cc79155cbc0f'

__all__ = [
    "MLBClient", "AsyncMLBClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
