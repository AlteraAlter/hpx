import httpx
from dataclasses import dataclass, field


@dataclass
class ClientConfig:
    base_url: str = ""
    timeout: httpx.Timeout = field(default_factory=lambda: httpx.Timeout(10.0))
    limits: httpx.Limits = field(
        default_factory=lambda: httpx.Limits(
            max_connections=100,
            max_keepalive_connections=20,
        )
    )
    headers: dict = field(default_factory=dict)
