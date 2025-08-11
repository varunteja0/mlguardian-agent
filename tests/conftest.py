import pytest

@pytest.fixture(autouse=True)
def disable_network(monkeypatch):
    """
    Prevent tests from making real HTTP calls. Tests can override monkeypatch
    if they want to allow network.
    """
    import requests
    class DummyResp:
        status_code = 200
        text = ""
    def fake_post(*args, **kwargs):
        return DummyResp()
    monkeypatch.setattr("requests.post", fake_post)
    yield
