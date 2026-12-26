import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('5 8\n1 3\n3 4\n11 12'), [[1, 8], [11, 12]])

    def test_boundary(self):
        self.assertEqual(transform('-5 -4\n1 2'), [[-5, -4], [1, 2]])

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='5 8\n1 3\n3 4\n11 12',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), [[1, 8], [11, 12]])

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), [[1, 8], [11, 12]])


if __name__ == "__main__":
    unittest.main()
