import json
import unittest
from pathlib import Path

from disease_guidance import build_disease_guidance


ROOT = Path(__file__).resolve().parent


class DiseaseGuidanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.labels = json.loads(
            (ROOT / 'models' / 'disease_classes.json').read_text(encoding='utf-8')
        )

    def test_every_model_class_has_complete_localized_guidance(self):
        for label in self.labels:
            for language in ('en', 'hi', 'mr'):
                with self.subTest(label=label, language=language):
                    result = build_disease_guidance(label, language)
                    self.assertTrue(result['description'])
                    self.assertTrue(result['symptoms'])
                    self.assertTrue(result['causes'])
                    self.assertTrue(result['nutrientDeficiency'])
                    self.assertTrue(result['applicationGuidance'])
                    self.assertTrue(result['treatmentNotice'])

    def test_every_prediction_includes_fertilizer_or_nutrient_support(self):
        for label in self.labels:
            for language in ('en', 'hi', 'mr'):
                with self.subTest(label=label, language=language):
                    result = build_disease_guidance(label, language)
                    self.assertEqual(result['nutritionStatus'], 'conditional')
                    self.assertGreaterEqual(len(result['fertilizers']), 1)

    def test_recommendations_include_complete_product_information(self):
        required = {
            'detailKey', 'imageKey', 'name', 'type', 'nutrients', 'suitableCrops', 'dosage',
            'why', 'benefits', 'application', 'usageInstructions', 'precautions',
        }
        for label in self.labels:
            for language in ('en', 'hi', 'mr'):
                for fertilizer in build_disease_guidance(label, language)['fertilizers']:
                    with self.subTest(label=label, language=language):
                        self.assertTrue(required.issubset(fertilizer))
                        self.assertTrue(all(fertilizer[key] for key in required))

    def test_recommended_images_exist_locally(self):
        filenames = {
            'npk': 'npk-iffco.png',
            'zinc': 'zinc-iffco.png',
        }
        for label in self.labels:
            for fertilizer in build_disease_guidance(label, 'en')['fertilizers']:
                image_path = ROOT / 'static' / 'images' / 'fertilizers' / filenames[fertilizer['imageKey']]
                self.assertTrue(image_path.is_file(), image_path)

    def test_healthy_results_only_show_soil_test_guided_routine_support(self):
        healthy_labels = [label for label in self.labels if label.endswith('___healthy')]
        self.assertTrue(healthy_labels)
        for label in healthy_labels:
            result = build_disease_guidance(label, 'en')
            self.assertEqual(result['nutritionStatus'], 'conditional')
            self.assertEqual(
                [fertilizer['detailKey'] for fertilizer in result['fertilizers']],
                ['soil_tested_plan'],
            )
            self.assertIn('does not cure', result['fertilizers'][0]['why'])

    def test_infectious_diseases_do_not_present_fertilizer_as_a_cure(self):
        for label in self.labels:
            if label.endswith('___healthy'):
                continue
            with self.subTest(label=label):
                result = build_disease_guidance(label, 'en')
                self.assertIn('does not cure', result['treatmentNotice'])
                self.assertTrue(
                    any(
                        phrase in fertilizer['why'].lower()
                        for fertilizer in result['fertilizers']
                        for phrase in ('does not cure', 'does not treat', 'cannot remove')
                    )
                )


if __name__ == '__main__':
    unittest.main()
