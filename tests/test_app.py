"""Tests for the Flask application."""

import unittest

from app import app


class TestApp(unittest.TestCase):
    """Test cases for the main application routes."""

    def setUp(self):
        """Set up test client."""
        self.client = app.test_client()
        self.client.testing = True

    def test_index_returns_200(self):
        """GET / should return 200."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_index_contains_title(self):
        """GET / should contain the page title."""
        response = self.client.get("/")
        self.assertIn(b"Docker Best Practices", response.data)

    def test_health_returns_ok(self):
        """GET /health should return status ok."""
        response = self.client.get("/health")
        data = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["status"], "ok")

    def test_health_contains_version(self):
        """GET /health should include version."""
        response = self.client.get("/health")
        data = response.get_json()
        self.assertIn("version", data)
        self.assertEqual(data["version"], "1.0.0")

    def test_info_returns_app_name(self):
        """GET /api/info should return app name."""
        response = self.client.get("/api/info")
        data = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["app"], "cache-layers-demo")


if __name__ == "__main__":
    unittest.main()
