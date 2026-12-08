"""Check pinned chat routes against the public router without making inference calls."""

import json
from pathlib import Path
from urllib.request import urlopen

import yaml


def check(mapping, catalog):
    api_id = mapping["provider_model_name"]
    repo, sep, partner = api_id.rpartition(":")
    if not sep or not repo or not partner:
        return "expected a provider-pinned Hub ID"
    route = next((p for p in catalog.get(repo, []) if p["provider"] == partner), None)
    if not route or route.get("status") != "live":
        return "no live listing for this exact model and partner"
    quote = route.get("pricing") or {}
    recorded = mapping["pricing"]
    if recorded["currency"] != "USD":
        return "router prices are in USD"
    for field, key in [
        ("input_per_million", "input"), ("output_per_million", "output"),
        ("cache_read_per_million", "input_cache_read"),
        ("cache_write_per_million", "input_cache_write"),
    ]:
        if recorded.get(field) != quote.get(key):
            return f"{field}: registry {recorded.get(field)}, router {quote.get(key)}"
    if recorded["input_per_million"] == recorded["output_per_million"] == 0 and route.get("is_free") is not True:
        return "zero prices without an explicit free route"
    if mapping.get("context_window_override") != route.get("context_length"):
        return "served context differs from the router"
    return None


def main():
    root = Path(__file__).resolve().parent
    url = yaml.safe_load((root / "providers/hugging-face.yaml").read_text())["api_base_url"]
    if url != "https://router.huggingface.co/v1":
        raise SystemExit("Expected the shared Hugging Face router")
    with urlopen(url + "/models", timeout=20) as response:
        catalog = {m["id"]: m["providers"] for m in json.load(response)["data"]}
    files = sorted((root / "mappings/hugging-face").glob("*.yaml"))
    errors = []
    for path in files:
        error = check(yaml.safe_load(path.read_text()), catalog)
        if error:
            errors.append(f"{path.name}: {error}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{len(files)} pinned routes verified against the public Hugging Face catalog")


if __name__ == "__main__":
    main()
