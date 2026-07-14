import unittest
from homework import add

class TestHomework(unittest.TestCase):
    def test_add_case(self):
        self.assertEqual(add(1, 2), 3)

if __name__ == '__main__':
    unittest.main()
