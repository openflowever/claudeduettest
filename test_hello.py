import unittest

from hello import greet


class GreetTests(unittest.TestCase):
    def test_default_name(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_custom_name(self):
        self.assertEqual(greet("Venu"), "Hello, Venu!")

    def test_blank_name_falls_back(self):
        self.assertEqual(greet("   "), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
