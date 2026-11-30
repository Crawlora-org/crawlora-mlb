"""Typed MLB client for the Crawlora hosted API."""

from .platform import MLBClient, AsyncMLBClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MLBClient
AsyncClient = AsyncMLBClient
__version__ = '0.2.0'
DISPLAY_NAME = 'MLB'
PLATFORM = 'mlb'
CONTRACT_REVISION = 'sha256:43340c8b33fa6f96b70c565b0f9f4af6ccfbfaaed2ba8c52a704ae12a790f827'

__all__ = [
    "MLBClient", "AsyncMLBClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
