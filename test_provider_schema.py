import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

from validate_registry import RegistryValidator


class ProviderLinksTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent
        self.validator = RegistryValidator(root)
        self.provider = yaml.safe_load((root / "providers/broadnet.yaml").read_text())

    def test_provider_links_are_required_and_separate_from_api_endpoints(self):
        alternate = "https://example.org/api/v2"
        with TemporaryDirectory() as directory:
            path = Path(directory) / "provider.yaml"
            for field in ("website", "api_documentation", "pricing_url"):
                for url in (None, "http://example.org", "https://user@example.org",
                            "https://example.org/?token=value", "/docs",
                            self.provider["api_base_url"] + "/", alternate, alternate + "#pricing",
                            "https://example.org/pricing#bad%XX"):
                    with self.subTest(field=field, url=url):
                        data = dict(self.provider, additional_api_base_urls=[alternate])
                        if url is None:
                            del data[field]
                        else:
                            data[field] = url
                        path.write_text(yaml.safe_dump(data))
                        result = self.validator.check_schema(path, "provider")
                        self.assertFalse(result.valid)
                        self.assertIn(field, [e.field for e in result.errors])

    def test_pricing_can_link_to_a_section(self):
        for section in ("pricing", "model-apis", "%E4%BB%B7%E6%A0%BC"):
            self.validator.provider_validator.validate({
                **self.provider, "pricing_url": f"https://example.org/plans#{section}",
            })

    def test_public_product_page_is_valid(self):
        self.validator.provider_validator.validate({
            **self.provider, "website": "https://www.example.org/ai/inference-api/",
        })
