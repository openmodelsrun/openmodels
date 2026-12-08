import unittest

from check_hugging_face_routes import check


class RouterCheckTest(unittest.TestCase):
    def setUp(self):
        self.mapping = {"provider_model_name": "org/model:partner", "context_window_override": 1024,
                        "pricing": {"currency": "USD", "input_per_million": 1, "output_per_million": 2}}
        self.route = {"provider": "partner", "status": "live", "context_length": 1024,
                      "pricing": {"input": 1, "output": 2}}
        self.catalog = {"org/model": [self.route]}

    def test_only_the_pinned_live_route_counts(self):
        self.assertIsNone(check(self.mapping, self.catalog))
        self.assertIsNotNone(check(self.mapping, {}))
        self.assertIsNotNone(check({**self.mapping, "provider_model_name": "org/model"}, self.catalog))
        self.assertIsNotNone(check({**self.mapping, "provider_model_name": "org/model:other"}, self.catalog))
        self.route["status"] = "error"
        self.assertIsNotNone(check(self.mapping, self.catalog))

    def test_public_price_and_context_must_match(self):
        self.assertIsNotNone(check({**self.mapping, "context_window_override": 2048}, self.catalog))
        self.route["pricing"]["input"] = 0.5
        self.assertIsNotNone(check(self.mapping, self.catalog))

    def test_missing_price_is_not_a_free_price(self):
        self.mapping["pricing"].update(input_per_million=0, output_per_million=0)
        self.route["pricing"] = {}
        self.assertIsNotNone(check(self.mapping, self.catalog))
        self.route["pricing"] = {"input": 0, "output": 0}
        self.assertIsNotNone(check(self.mapping, self.catalog))
        self.route["is_free"] = True
        self.assertIsNone(check(self.mapping, self.catalog))
