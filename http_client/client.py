from ast import excepthandler

import httpx
from typing import Optional, Any

from .config import ClientConfig
from .exceptions import HttpClientError
from .retry import request_retry

class HttpClient:
    """
    Simpl asynchronous HTTP client with retry logic and configurable settings.
    """
    
    def __init__(self, config: Optional[ClientConfig] = None) -> None:
        self.config = config or ClientConfig()
        self._client: httpx.AsyncClient | None = None
        
    async def start(self) -> None:
        if self._client is None:
            self._client = httpx.AsyncClient(
                base_url=self.config.base_url,
                timeout=self.config.timeout,
                limits=self.config.limits,
                headers=self.config.headers,
            )
            
            
    async def stop(self) -> None:
        if self._client:
            await self._client.aclose()
            self._client = None
            
            
    async def request(self, method: str, url:str, **kwargs:Any) -> httpx.Response:
        if not self._client:
            raise RuntimeError("Client not started")
        
        try:
            response = await request_retry(self._client, method, url, **kwargs)
            
            if not response:
                raise httpx.HTTPError(f"Response is {response}")
            
            else:
                response.raise_for_status()
                return response
            
        except httpx.HTTPError as e:
            raise HttpClientError(str(e)) from e
        
        
    async def get(self, url: str, **kwargs: Any) -> httpx.Response:
        return await self.request("GET", url, **kwargs)

        
    async def post(self, url, **kwargs: Any) -> httpx.Response:
        return await self.request("POST", url, **kwargs)