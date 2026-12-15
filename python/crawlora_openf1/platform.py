"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class OpenF1Client(CrawloraClient):
    """Synchronous OpenF1 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-openf1-python/0.1.0')
        super().__init__(*args, **kwargs)

    def car_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-car-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def championship_drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-championship-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    def championship_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-championship-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    def intervals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-intervals', params, response_type=response_type, timeout=timeout, headers=headers)

    def laps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-laps', params, response_type=response_type, timeout=timeout, headers=headers)

    def location(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-location', params, response_type=response_type, timeout=timeout, headers=headers)

    def meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    def overtakes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-overtakes', params, response_type=response_type, timeout=timeout, headers=headers)

    def pit(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-pit', params, response_type=response_type, timeout=timeout, headers=headers)

    def position(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-position', params, response_type=response_type, timeout=timeout, headers=headers)

    def race_control(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-race-control', params, response_type=response_type, timeout=timeout, headers=headers)

    def session_result(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-session-result', params, response_type=response_type, timeout=timeout, headers=headers)

    def sessions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-sessions', params, response_type=response_type, timeout=timeout, headers=headers)

    def starting_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-starting-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    def stints(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-stints', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_radio(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-team-radio', params, response_type=response_type, timeout=timeout, headers=headers)

    def weather(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('openf1-weather', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncOpenF1Client(AsyncCrawloraClient):
    """Asynchronous OpenF1 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-openf1-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def car_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-car-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def championship_drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-championship-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def championship_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-championship-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def intervals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-intervals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def laps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-laps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def location(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-location', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def overtakes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-overtakes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pit(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-pit', params, response_type=response_type, timeout=timeout, headers=headers)

    async def position(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-position', params, response_type=response_type, timeout=timeout, headers=headers)

    async def race_control(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-race-control', params, response_type=response_type, timeout=timeout, headers=headers)

    async def session_result(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-session-result', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sessions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-sessions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def starting_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-starting-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stints(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-stints', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_radio(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-team-radio', params, response_type=response_type, timeout=timeout, headers=headers)

    async def weather(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('openf1-weather', params, response_type=response_type, timeout=timeout, headers=headers)
