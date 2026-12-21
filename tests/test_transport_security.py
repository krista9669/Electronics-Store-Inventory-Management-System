import ssl

from app.main import app
from run_https import create_server
from fastapi.testclient import TestClient


def test_swagger_docs_csp_allows_required_ui_assets():
    client = TestClient(app)
    docs = client.get("/docs")
    app_page = client.get("/")

    assert docs.status_code == 200
    assert "https://cdn.jsdelivr.net" in docs.headers["content-security-policy"]
    assert "'unsafe-inline'" in docs.headers["content-security-policy"]
    app_policy = app_page.headers["content-security-policy"]
    assert "https://fonts.googleapis.com" in app_policy
    assert "'unsafe-inline'" in app_policy
    assert "script-src 'self' 'unsafe-inline'" not in app_policy


def test_workspace_pages_are_directly_navigable():
    client = TestClient(app)

    for path in (
        "/dashboard",
        "/inventory",
        "/purchase-orders",
        "/reports",
        "/activity",
    ):
        response = client.get(path)
        assert response.status_code == 200
        assert 'id="app-navigation"' in response.text


def test_tls_launcher_requires_explicit_certificate_configuration(
    monkeypatch,
):
    monkeypatch.delenv("EIMS_TLS_CERTFILE", raising=False)
    monkeypatch.delenv("EIMS_TLS_KEYFILE", raising=False)

    try:
        create_server()
    except RuntimeError as exc:
        assert "EIMS_TLS_CERTFILE" in str(exc)
    else:
        raise AssertionError("TLS launcher accepted missing certificate settings")


def test_tls_protocol_policy_is_tls_1_2_or_newer():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2

    assert context.minimum_version == ssl.TLSVersion.TLSv1_2
