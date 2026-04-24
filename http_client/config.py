import httpx
from dataclasses import dataclass, field

@dataclass
class ClientConfig:
    base_url: str = ""
    timeout: httpx.Timeout = httpx.Timeout(10)
    limits: httpx.Limits = httpx.Limits(
        max_connections=100,
        max_keepalive_connections=20,
    )
    headers: dict = field(default_factory=dict)