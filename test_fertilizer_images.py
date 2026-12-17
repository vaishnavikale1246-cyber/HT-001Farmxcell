import unittest
from hashlib import sha256
from pathlib import Path

from fertilizer_images import FERTILIZER_IMAGE_FILES, fertilizer_image_key


ROOT = Path(__file__).resolve().parent


class FertilizerImageTests(unittest.TestCase):
    def test_exact_products_receive_their_correct_photos(self):
        expected = {
            'Neem Coated Urea': 'urea',
            'DAP': 'dap',
            'Muriate of Potash': 'mop',
            'Single Super Phosphate': 'ssp',
            'NPK 10-26-26': 'npk',
            'Zinc Sulphate Monohydrate 33%': 'zinc',
            'Boron 14.5%': 'micronutrient',
            'Rhizobium Biofertilizer': 'biofertilizer',
            'Sagarika Seaweed Granules': 'organic',
            'Nano Urea Plus': 'nano-urea',
            'Nano DAP': 'nano-dap',
        }
        for name, image_key in expected.items():
            with self.subTest(name=name):
                self.assertEqual(fertilizer_image_key(name), image_key)

    def test_unrelated_products_do_not_reuse_representative_photos(self):
        products = (
            'Azotobacter Biofertilizer',
            'Vermicompost',
            'Ferrous Sulphate',
            'NPK 12-32-16',
            'Zinc EDTA',
            'Urea Phosphate',
        )
        for name in products:
            with self.subTest(name=name):
                self.assertIsNone(fertilizer_image_key(name))

    def test_product_photo_files_are_present_and_unique(self):
        hashes = {}
        for filename in FERTILIZER_IMAGE_FILES.values():
            image_path = ROOT / 'static' / 'images' / 'fertilizers' / filename
            self.assertTrue(image_path.is_file(), image_path)
            digest = sha256(image_path.read_bytes()).hexdigest()
            self.assertNotIn(digest, hashes, f'{filename} duplicates {hashes.get(digest)}')
            hashes[digest] = filename

    def test_neutral_fallback_image_exists(self):
        fallback = ROOT / 'static' / 'images' / 'fertilizers' / 'fertilizer-fallback.svg'
        self.assertTrue(fallback.is_file(), fallback)


if __name__ == '__main__':
    unittest.main()
