"""Typesetting removal must preserve the artwork around reviewed text boxes."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('original_art', ROOT/'scripts/prepare_original_books.py')
art = importlib.util.module_from_spec(spec)
spec.loader.exec_module(art)


class OriginalArtTests(unittest.TestCase):
    def test_light_letters_are_removed_without_erasing_the_blue_background(self):
        try:
            import cv2
            import numpy as np
            from PIL import Image, ImageDraw
        except ImportError:
            self.skipTest('原画处理检查需要 Pillow、numpy 和 opencv')
        image = Image.new('RGB', (300, 150), (85, 155, 190))
        draw = ImageDraw.Draw(image)
        draw.text((35, 40), 'White story text', fill='white')
        draw.ellipse((210, 25, 275, 120), fill=(240, 195, 35))
        before = np.array(image)
        result = np.array(art.remove_typesetting(image, [{
            'box': [.1, .24, .5, .18], 'light_ink_threshold': 175,
        }]))
        self.assertGreater(int(before[35:65, 30:180].max()), 240)
        self.assertLess(int(np.abs(result[35:65, 30:180].astype(int) - (85, 155, 190)).max()), 6)
        np.testing.assert_array_equal(result[:, 200:], before[:, 200:])


if __name__ == '__main__':
    unittest.main()
