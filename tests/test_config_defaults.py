import unittest

from config import _ensure_defaults


class ConfigDefaultsTests(unittest.TestCase):
    def test_minimal_config_contains_screen_analyzer_requirements(self):
        config = _ensure_defaults({"screen": {"width": 720, "height": 1600}})

        self.assertIn("detection", config)
        self.assertEqual(config["detection"]["brightness"]["threshold"], 200)
        self.assertEqual(config["detection"]["color"]["white_range"], [0, 0, 200, 180, 50, 255])
        self.assertEqual(config["screen"]["left_lanes"], [0.15, 0.25, 0.35])
        self.assertEqual(config["screen"]["right_lanes"], [0.65, 0.75, 0.85])
        self.assertEqual(config["screen"]["width"], 720)

    def test_partial_nested_detection_config_is_completed_without_overwrite(self):
        config = _ensure_defaults({
            "detection": {"brightness": {"threshold": 190}},
            "screen": {"left_lanes": [0.1, 0.2, 0.3]},
        })

        self.assertEqual(config["detection"]["brightness"]["threshold"], 190)
        self.assertEqual(config["detection"]["brightness"]["min_contour_area"], 50)
        self.assertEqual(config["detection"]["color"]["color_range"], [0, 80, 150, 180, 255, 255])
        self.assertEqual(config["screen"]["left_lanes"], [0.1, 0.2, 0.3])
        self.assertEqual(config["screen"]["right_lanes"], [0.65, 0.75, 0.85])

    def test_default_nested_values_are_not_shared_between_configs(self):
        first = _ensure_defaults({})
        second = _ensure_defaults({})
        first["detection"]["brightness"]["threshold"] = 123

        self.assertEqual(second["detection"]["brightness"]["threshold"], 200)


if __name__ == "__main__":
    unittest.main()
