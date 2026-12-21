import unittest

from app import route


class AppTests(unittest.TestCase):
    def test_home(self):
        status, body = route("/")
        self.assertEqual(status, 200)
        self.assertIn("CI/CD", body)

    def test_health(self):
        self.assertEqual(route("/health"), (200, "OK"))

    def test_not_found(self):
        self.assertEqual(route("/unknown")[0], 404)
