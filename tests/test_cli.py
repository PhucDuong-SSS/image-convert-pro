import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

class CLITests(unittest.TestCase):
    def test_cli_unicode_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / 'ảnh 01.png'
            Image.new('RGB', (30, 20), 'red').save(source)
            output = root / 'output folder'
            result = subprocess.run([sys.executable, '-m', 'image_convert', str(source), '-o', str(output), '--prefix', 'test'], capture_output=True, env={**os.environ, "PYTHONIOENCODING": "cp1252:strict"})
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((output / 'test-001.webp').is_file())
            self.assertTrue(source.is_file())
            self.assertIn(source.name, result.stdout.decode("utf-8"))
