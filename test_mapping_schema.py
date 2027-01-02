import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

import yaml

from validate_registry import RegistryValidator


class MappingTokenLimitTest(unittest.TestCase):
    fields = ("maximum_input_tokens", "maximum_output_tokens")

    def setUp(self):
        root = Path(__file__).resolve().parent
        self.validator = RegistryValidator(root).mapping_validator
        self.mapping = yaml.safe_load((root / "mappings/.example-extended-pricing.yaml").read_text())
        for field in self.fields:
            self.mapping.pop(field, None)

    def test_limits_are_independently_optional(self):
        self.validator.validate(self.mapping)
        for field in self.fields:
            for limit in (None, 1, 8192, 10_000_000):
                with self.subTest(field=field, limit=limit):
                    self.validator.validate({**self.mapping, field: limit})

    def test_input_and_output_can_share_a_context_window(self):
        self.validator.validate({
            **self.mapping, "context_window_override": 262144,
            "maximum_input_tokens": 262144, "maximum_output_tokens": 32768,
        })

    def test_invalid_limits_are_rejected(self):
        for field in self.fields:
            for limit in (0, -1, 1.5, "8192", True, 10_000_001):
                with self.subTest(field=field, limit=limit):
                    self.assertFalse(self.validator.is_valid({**self.mapping, field: limit}))


class MappingRegionsTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent
        self.registry = RegistryValidator(root)
        self.mapping = yaml.safe_load((root / "mappings/.example-extended-pricing.yaml").read_text())

    def test_published_and_unspecified_regions(self):
        validator = self.registry.mapping_validator
        for regions in ([], ["us"], ["us", "eu"], ["us-east-1"], ["global"]):
            with self.subTest(regions=regions):
                validator.validate({**self.mapping, "available_regions": regions})
        for regions in (["US"], ["usa"], ["zz"], ["us", "us"], ["us-east"]):
            with self.subTest(regions=regions):
                self.assertFalse(validator.is_valid({**self.mapping, "available_regions": regions}))

    def test_us_mapping_requires_provider_coverage(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            self.registry.registry_path = base
            for folder in ("providers", "models", "mappings"):
                (base / folder).mkdir()
            (base / "models/m.yaml").write_text("id: m\n")
            (base / "mappings/m.yaml").write_text("model_id: m\nprovider_id: p\navailable_regions: [us]\n")
            provider = base / "providers/p.yaml"
            for regions in (["us"], ["global"]):
                with self.subTest(regions=regions):
                    provider.write_text(yaml.safe_dump({"id": "p", "regions": regions}))
                    self.assertEqual(self.registry.check_referential_integrity(), [])
            provider.write_text("id: p\nregions: [eu]\n")
            errors = self.registry.check_referential_integrity()
            self.assertIn("available_regions not declared by provider p: us", errors[0])


class RouteRestrictionsTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent
        self.validator = RegistryValidator(root).mapping_validator
        self.mapping = yaml.safe_load((root / "mappings/linkrra/deepseek-v4-1-flash-1214.yaml").read_text())
        self.proof = {"source_url": "https://example.org/models", "checked_at": "2026-12-24"}

    def valid(self, facts):
        return self.validator.is_valid({**self.mapping, "route_restrictions": facts})

    def test_route_endpoint_must_be_approved_by_its_provider(self):
        endpoint = "https://api.eu.example.org/v1"
        facts = {**self.proof, "api_base_url": endpoint}
        self.assertTrue(self.valid(facts))
        for bad in ("http://api.example.org", "https://key@example.org", endpoint + "?x=1", endpoint + " \n"):
            self.assertFalse(self.valid({**facts, "api_base_url": bad}))
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            for folder in ("providers", "models", "mappings"):
                (base / folder).mkdir()
            (base / "models/m.yaml").write_text("id: m\n")
            (base / "providers/p.yaml").write_text(yaml.safe_dump({"id": "p", "additional_api_base_urls": [endpoint]}))
            validator = RegistryValidator(Path(__file__).resolve().parent)
            validator.registry_path = base
            path = base / "mappings/m.yaml"
            mapping = {"provider_id": "p", "model_id": "m", "route_restrictions": facts}
            path.write_text(yaml.safe_dump(mapping))
            self.assertEqual(validator.check_referential_integrity(), [])
            facts["api_base_url"] = "https://unlisted.example.org/v1"
            path.write_text(yaml.safe_dump(mapping))
            self.assertIn("not declared by provider p", validator.check_referential_integrity()[0])

    def test_partial_declarations_and_removal(self):
        self.validator.validate(self.mapping)
        self.assertTrue(self.valid(None))
        for facts in (
            {"routing": "partner"}, {"text_only": True},
            {"routing": "partner", "partner_name": "Venice", "text_only": True},
            {"tool_calling": "not_advertised"}, {"tool_calling": "unsupported"},
            {"routing": "provider_with_partner_fallback", "provider_cache_read_per_million": 0},
        ):
            with self.subTest(facts=facts):
                self.assertTrue(self.valid({**self.proof, **facts}))

    def test_extra_input_tokens_require_a_mode_count_and_evidence(self):
        def valid(charge, proof):
            return self.valid({**proof, "extra_input_tokens_per_request": charge})

        for mode in ("estimate", "up_to"):
            for tokens in (1, 2000, 10_000_000):
                charge = {"mode": mode, "tokens": tokens}
                self.assertTrue(valid(charge, self.proof))
                self.assertFalse(valid(charge, {}))
        for charge in (
            None, 2000, {}, {"tokens": 2000}, {"mode": "up_to"},
            {"mode": "unknown", "tokens": 2000},
            {"mode": "estimate", "tokens": 2000, "cached": True},
            *({"mode": "up_to", "tokens": n} for n in (0, -1, 1.5, True, "2000", None, 10_000_001)),
        ):
            with self.subTest(charge=charge):
                self.assertFalse(valid(charge, self.proof))

    def test_incomplete_unverified_and_contradictory_facts(self):
        for limits in (
            {}, self.proof, {"routing": "partner"}, {"text_only": True, "checked_at": "2026-12-24"},
            {**self.proof, "text_only": False}, {**self.proof, "text_only": "true"},
            {**self.proof, "routing": "unknown"}, {**self.proof, "tool_calling": False},
            {**self.proof, "partner_name": "Venice"},
            {**self.proof, "routing": "provider_with_partner_fallback", "partner_name": "Venice"},
            *({**self.proof, "routing": "partner", "partner_name": name}
              for name in ["", "  ", " Venice", "A\nB", "x" * 81, True]),
            {**self.proof, "tools": "not_advertised"},
            {**self.proof, "provider_cache_read_per_million": 1},
            {**self.proof, "routing": "partner", "provider_cache_read_per_million": 1},
            {**self.proof, "routing": "provider_with_partner_fallback", "provider_cache_read_per_million": -1},
            {**self.proof, "text_only": True, "checked_at": "2026-02-30"},
            *({**self.proof, "routing": "partner", "source_url": url}
              for url in ["http://example.org", "javascript:alert(1)", "https://", "https://user@example.org"]),
        ):
            with self.subTest(limits=limits):
                self.assertFalse(self.valid(limits))
