"""Health check tests."""


def test_root_endpoint(client):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health_check(client):
    """Test basic health check."""
    response = client.get("/health/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_health_check_db(client):
    """Test database health check."""
    response = client.get("/health/db")
    assert response.status_code == 200
    data = response.json()
    assert "database" in data


def test_health_check_vector(client):
    """Test vector store health check."""
    response = client.get("/health/vector")
    assert response.status_code == 200
    data = response.json()
    assert "vector_store" in data

