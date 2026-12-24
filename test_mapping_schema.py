import unittest
from pathlib import Path

import yaml

from validate_registry import RegistryValidator


class MappingOutputLimitTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent
        self.validator = RegistryValidator(root).mapping_validator
        self.mapping = yaml.safe_load((root / "mappings/.example-extended-pricing.yaml").read_text())
        self.mapping.pop("maximum_output_tokens", None)

    def test_output_limit_is_optional(self):
        self.validator.validate(self.mapping)
        for limit in (None, 1, 8192, 10_000_000):
            with self.subTest(limit=limit):
                self.validator.validate({**self.mapping, "maximum_output_tokens": limit})

    def test_invalid_output_limits_are_rejected(self):
        for limit in (0, -1, 1.5, "8192", True, 10_000_001):
            with self.subTest(limit=limit):
                self.assertFalse(self.validator.is_valid({**self.mapping, "maximum_output_tokens": limit}))
