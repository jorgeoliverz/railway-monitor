import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def create_session(
    max_retries: int,
    backoff_factor: float
) -> requests.Session:
    """Create an HTTP session with a configurable retry policy."""

    retry = Retry(
        total=max_retries,
        backoff_factor=backoff_factor,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True,
    )

    adapter = HTTPAdapter(max_retries=retry)

    session = requests.Session()
    session.mount("https://", adapter)

    return session

def get_response(
    session: requests.Session,
    url: str,
    timeout: int,
    headers: dict[str, str] | None = None,
    stream: bool = False
) -> requests.Response:
    """Execute an HTTP GET request and validate the response."""

    response = session.get(
        url,
        timeout=timeout,
        headers=headers,
        stream=stream
    )
    try:
        response.raise_for_status()
    except requests.HTTPError:
        response.close()
        raise
    
    return response