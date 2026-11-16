from pathlib import Path
import unittest

class CopyContract(unittest.TestCase):
    def test_greeting_literal(self):
        self.assertIn("Welcome back, Maya!", Path(__file__).with_name("index.html").read_text())

if __name__ == "__main__":
    unittest.main()
