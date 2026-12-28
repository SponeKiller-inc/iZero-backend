from collections.abc import Iterator
from threading import Thread
from time import sleep

import httpx
import pytest
import uvicorn

from app.infrastructure.api.main import app


@pytest.fixture(scope="session")
def server_address() -> Iterator[str]:
    """Address of the application served by uvicorn."""
    config = uvicorn.Config(app)
    server = uvicorn.Server(config)
    # The server runs in a thread, not in a process, so that the requests
    # share the transaction of the test
    thread = Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        assert thread.is_alive(), "uvicorn did not start"
        sleep(0.01)
    yield f"{config.host}:{config.port}"
    server.should_exit = True
    thread.join()


@pytest.fixture
def anonymous_client(server_address, app_sessions) -> Iterator[httpx.Client]:
    """HTTP client of the running application without a signed-in user."""

    def terminate_tls(request: httpx.Request) -> None:
        """Passes the request to uvicorn over http, as a proxy does."""
        request.url = request.url.copy_with(scheme="http")

    with httpx.Client(
        # The sid cookie is sent back only over https
        base_url=f"https://{server_address}",
        event_hooks={"request": [terminate_tls]},
        verify=False,
        timeout=None,
    ) as client:
        yield client


@pytest.fixture
def client(anonymous_client, access_token):
    """Client with a registered and signed-in user."""
    anonymous_client.headers["Authorization"] = f"Bearer {access_token}"
    return anonymous_client
