import json
import unittest
from unittest.mock import MagicMock
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import CapstoneHandler, APP_VERSION, APP_NAME

class TestCapstoneApp(unittest.TestCase):

    def setUp(self):
        self.handler = CapstoneHandler.__new__(CapstoneHandler)
        self.handler.wfile = MagicMock()
        self.handler.send_response = MagicMock()
        self.handler.send_header = MagicMock()
        self.handler.end_headers = MagicMock()
        self.handler.log_date_time_string = MagicMock(
            return_value="2026-06-01 00:00:00"
        )

    # ---- Health endpoint ----

    def test_health_returns_200(self):
        self.handler.health()
        self.handler.send_response.assert_called_with(200)

    def test_health_returns_healthy_status(self):
        self.handler.health()
        data = json.loads(
            self.handler.wfile.write.call_args[0][0].decode()
        )
        self.assertEqual(data["status"], "healthy")

    def test_health_returns_version(self):
        self.handler.health()
        data = json.loads(
            self.handler.wfile.write.call_args[0][0].decode()
        )
        self.assertEqual(data["version"], APP_VERSION)

    def test_health_returns_timestamp(self):
        self.handler.health()
        data = json.loads(
            self.handler.wfile.write.call_args[0][0].decode()
        )
        self.assertIn("timestamp", data)

    # ---- Info endpoint ----

    def test_info_returns_200(self):
        self.handler.info()
        self.handler.send_response.assert_called_with(200)

    def test_info_returns_all_fields(self):
        self.handler.info()
        data = json.loads(
            self.handler.wfile.write.call_args[0][0].decode()
        )
        for field in ["name", "version", "environment", "hostname", "timestamp"]:
            self.assertIn(field, data)

    def test_info_returns_correct_name(self):
        self.handler.info()
        data = json.loads(
            self.handler.wfile.write.call_args[0][0].decode()
        )
        self.assertEqual(data["name"], APP_NAME)

    # ---- Home endpoint ----

    def test_home_returns_200(self):
        self.handler.path = "/"
        self.handler.home()
        self.handler.send_response.assert_called_with(200)

    def test_home_returns_html(self):
        self.handler.path = "/"
        self.handler.home()
        html = self.handler.wfile.write.call_args[0][0].decode()
        self.assertIn("<html>", html)
        self.assertIn(APP_VERSION, html)

    # ---- General ----

    def test_version_is_set(self):
        self.assertIsNotNone(APP_VERSION)
        self.assertNotEqual(APP_VERSION, "")

    def test_app_name_is_set(self):
        self.assertIsNotNone(APP_NAME)
        self.assertNotEqual(APP_NAME, "")

if __name__ == "__main__":
    unittest.main()