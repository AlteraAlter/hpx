import asyncio
import random
import httpx


async def request_retry(
    client: httpx.AsyncClient, method: str, url: str, **kwargs
) -> httpx.Response | None:
    max_retries = 3
    base_delay = 0.5

    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt + 1} for {method} {url}")
            response = await client.request(method, url, **kwargs)

            print(f"Received response with status code {response.status_code}")
            if response.status_code < 500 and response.status_code != 429:
                return response
        except (httpx.ConnectTimeout, httpx.ReadTimeout):
            pass  # retry

        if attempt == max_retries:
            raise

        # jitter
        delay = base_delay * (2**attempt)
        delay += random.uniform(0, 0.3)

        await asyncio.sleep(delay)
