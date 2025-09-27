import unittest

from src import main


class TestGreet(unittest.TestCase):
    def test_greet_returns_expected_string(self):
        expected = "Hello from OpenAI-Sora-SV minimal Python example"
        self.assertEqual(main.greet(), expected)


if __name__ == "__main__":
    unittest.main()
