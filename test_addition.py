import unittest
from addition import a, b


class TestAddition(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(a + b, 20)


if __name__ == "__main__":
    unittest.main()
