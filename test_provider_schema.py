import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

from validate_registry import RegistryValidator


class ProviderWebsiteTest(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parent
        self.validator = RegistryValidator(root)
        self.provider = yaml.safe_load((root / "providers/broadnet.yaml").read_text())

    def test_website_is_required_and_separate_from_api(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "provider.yaml"
            for website in (None, "http://example.org", "https://user@example.org",
                            "https://example.org/?token=value", "/docs", self.provider["api_base_url"] + "/"):
                with self.subTest(website=website):
                    data = dict(self.provider)
                    if website is None:
                        del data["website"]
                    else:
                        data["website"] = website
                    path.write_text(yaml.safe_dump(data))
                    result = self.validator.check_schema(path, "provider")
                    self.assertFalse(result.valid)
                    self.assertIn("website", [e.field for e in result.errors])

    def test_public_product_page_is_valid(self):
        self.validator.provider_validator.validate({
            **self.provider, "website": "https://www.example.org/ai/inference-api/",
        })
