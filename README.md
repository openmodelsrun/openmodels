# OpenModels Registry

OpenModels is a community-maintained registry of AI models and inference providers. Use it to compare prices, limits, and API compatibility for the same model across providers. Each **mapping** connects a model to a provider and records the API model ID, pricing, and any route restrictions.

**[273 models](models/) · [72 providers](providers/) · [498 mappings](mappings/)**

[Registry v1.31.0](https://github.com/openmodelsrun/openmodels/releases/tag/v1.31.0) · December 29, 2026 · [Compare with v1.30.0](https://github.com/openmodelsrun/openmodels/compare/v1.30.0...v1.31.0)

[Browse models](https://openmodels.run/models) · [Compare models](https://openmodels.run/compare) · [Explore providers](https://openmodels.run/providers) · [Contribute](#contributing)

## Overview

[Version 1.31.0](CHANGELOG.md) adds 25 mappings across three new providers. All 25 use partner routing. For an example, compare the IDs and context windows for [GLM-5.4](models/glm-5-4.yaml).

| Provider | New mappings | GLM-5.4 API model ID | Context window (tokens) |
| --- | ---: | --- | ---: |
| [Flatkey](mappings/flatkey/) | 11 | [`glm-5.4`](mappings/flatkey/glm-5-4.yaml) | 1,000,000 |
| [MartLLM](mappings/martllm/) | 9 | [`z-ai/glm-5.4`](mappings/martllm/glm-5-4.yaml) | 1,000,000 |
| [DropRouter](mappings/droprouter/) | 5 | [`glm-5.4`](mappings/droprouter/glm-5-4.yaml) | 1,048,576 |

On the [GLM-5.4 page](https://openmodels.run/models/glm-5-4#providers), compare each provider’s terms and open Quick Start for TypeScript, Python, and cURL examples. [MartLLM](providers/martllm.yaml) and [DropRouter](providers/droprouter.yaml) use dynamic pricing. Their YAML files record the rates at the time of each check.

## Coverage

The [registry totals](https://api.openmodels.run/api/stats) include models and providers without a current mapping. The 498 mappings connect **207 distinct models to 70 providers**. Model counts use registry IDs, so the two records named Gemma 4 31B each count once.

The [active catalog](https://api.openmodels.run/api/catalog/routes) lists **494 routes for 206 models across 70 providers**. It excludes four mappings for the deprecated [Gemini 4 Argon](models/gemini-4-argon.yaml). The registry preserves those records for reference.

| Vendor | Models |
|--------|--------|
| Amazon | Amazon Ergo 1.0 |
| OpenAI | GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6 Sol, GPT-6 Luna, GPT-6 Astra, GPT-5.6 Terra, GPT-5.6 Sol, GPT-5.6 Luna, GPT-5.5, GPT-5.4 Mini, GPT-OSS 120B, GPT-OSS 20B, GPT-5.4, GPT-5.5 Pro, GPT-5, GPT-4 |
| Anthropic | Claude Opus 5.6, Claude Sonnet 5.6, Claude Fable 5.2, Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5, Claude Fable 5.1, Claude Opus 5, Claude Sonnet 5, Claude Mythos 5, Claude Fable 5, Claude Opus 4.8, Claude Opus 4.7, Claude Sonnet 4.6, Claude Opus 4.6, Claude Sonnet 4.5, Claude Haiku 4.5, Claude 3 Opus |
| Google | Gemini Helium, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini 4 Carbon, Gemini 4 Argon, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash Cyber, Gemini 3.5 Pro, Gemini 3.5 Flash, Gemini 3.1 Pro, Gemini 3.1 Flash-Lite, Gemini 3 Flash, Gemini 2.5 Pro, Gemini 2.5 Flash, DiffusionGemma, Gemma 4 E2B, Gemma 4 E4B, Gemma 4 12B, Gemma 4 26B, Gemma 4 31B ([`gemma-4`](models/gemma-4.yaml), [`gemma-4-31b`](models/gemma-4-31b.yaml)), Gemma 3 1B, Gemma 3 4B, Gemma 3 12B, Gemma 3 27B |
| xAI | Grok 5 Beta, Grok 4.7, Grok 4.6, Grok 4.5, Grok 4.3, Grok 4.20, Grok 4.1 Fast, Grok 4 |
| DeepSeek | DeepSeek V4.1 Flash 1214, DeepSeek V4.1 Flash 1017, DeepSeek V4 Flash 0731, DeepSeek V4 Flash Vision Exp, DeepSeek V4 Pro, DeepSeek V4 Flash, DeepSeek V4, DeepSeek R1, DeepSeek V3 |
| Meta | Muse Ember 1.1, Muse Ember, Muse Glimmer 1.5, Muse Glimmer 30B, Muse Spark 1.3, Muse Spark 1.2, Muse Spark 1.1, Muse Spark Open, Muse Spark, Muse Wonder Full, Muse Wonder, Llama 4 Scout, Llama 4 Maverick, Llama 3.3 70B Instruct, Llama 3.2 3B Instruct, Llama 3.2 11B Vision Instruct, Llama 3.2 90B Vision Instruct, Llama 3.1 8B Instruct |
| Kakao | Kanana-2-o-1.3B |
| Mistral | Mistral 5 Flash Preview, Mistral 5 Nano Preview, Mistral Large 4, Mistral Small 4, Mistral Medium 3.5, Mistral Large 3, Devstral 2, Mistral Small 3.1, Codestral |
| Alibaba | Qwen4-Max, Qwen4-35B-A3B, Qwen 3.8 Max Prime, Qwen 3.8 Omni Flash, Qwen 3.8 Flash, Qwen3.8-Flash-Next, Qwen 3.8 Max, Qwen 3.8 2.4T-A95B, Qwen 3.8 27B, Qwen Flash Character, Qwen 3.7 Flash, Qwen 3.7 Plus, Qwen 3.7 Max, Qwen 3.6 27B, Qwen 3.6 35B-A3B, Qwen 3.6 Plus, Qwen 3.6, Qwen3 Coder, Qwen3 Coder 30B A3B Instruct, Qwen3 Embedding 0.6B, Qwen3 VL 30B A3B Instruct, Qwen3 235B, Qwen3 32B, Qwen3 30B A3B Instruct 2507, QwQ 32B |
| Moonshot | Kimi K3.2 Flash, Kimi K3.1 Pro, Kimi K3, Kimi K2.7 Code, Kimi K2.6 |
| Cohere | Command A+, Command A, Command R7B |
| Cohere For AI | Tiny Aya, Aya Expanse 32B |
| Zhipu | GLM-5.4, GLM-5.3-Prime, GLM-5.3-FlashX, GLM-5.3-Flash, GLM-5.3, GLM-5.2, GLM-5.1, GLM-4.7 |
| MiniMax | MiniMax M4, MiniMax M3.1 Flash, MiniMax M3, MiniMax M2.7 |
| China Telecom (TeleAI) | Xing4.1 Flash, Xing4.1 Preview, Xing4.0-29B-A4B |
| Sarvam AI | Sarvam-M, Sarvam-105B, Sarvam-30B, Sarvam-1 |
| Sakana AI | Sakana Fugu Ultra v2, Sakana Fugu Max, Sakana Namazu, Sakana Fugu Ultra, Sakana Fugu |
| Motif Technologies | Motif 3 Beta |
| Thinking Machines Lab | Inkling 2 Mini, Inkling 2 Small, Inkling, Inkling Small |
| OpenBMB | MiniCPM-V 4.6 |
| NVIDIA | Nemotron-Labs Dory 2.0 4B, Nemotron-Labs Cascade-3 30B-A3B, Nemotron 3.5 Bolt 74B-A9B 24GB, Nemotron 3.5 Lightning, Nemotron 3.5 Super VL, Nemotron 3 Ultra, Nemotron 3 Super 120B, Nemotron Nano 9B v2 |
| Microsoft | MAI Code 2, MAI Code 2 Flash, Aion 1.0 Instruct 2.3B, Phi-4 Mini, Phi-4 |
| OVHai LLM | Olala v1.0 mini 7A1B |
| Yandex | YandexGPT 5 Lite |
| Sber | GigaChat 3.1 Ultra, GigaChat 3.1 Lightning |
| ISSAI | ISSAI KazLLM 1.0 70B |
| Astana Hub | AlemLLM |
| IBM | Granite 4.2 30B, Granite 4.2 8B, Granite 4.2 3B, Granite Speech 5.0 470M TurboCTC, Granite Speech 5.0 470M TurboCTC NC, Granite 4.1 30B, Granite 4.1 8B |
| Xiaomi | MiMo-V2.6-Pro, MiMo-V2.6-Flash, MiMo-V2.5-Pro |
| MTS AI | Cotype Nano |
| Tencent | Hy4.1 Flash, Hy4, Hy4 Flash, WeVisOne-VL 2B, WeVisOne-VL 4B, Hy4 Preview, Hy3, Hy3 Preview, Hy-MT2-1.8B, Hy-MT2-7B, Hy-MT2-30B-A3B |
| Recursive | Recursive Flint |
| Poolside | Laguna S 2.1, Laguna XS 2.1, Laguna M.1 |
| AI21 Labs | Jamba Large 1.7 |
| TII | Falcon-H1, Falcon 3 10B |
| 01.AI | Yi-Lightning |
| Writer | Palmyra X5 |
| Databricks | DBRX |
| Snowflake | Snowflake Arctic |
| Stability AI | StableLM 2 12B |
| Uzbek LLM Lab | Alloma 8B Instruct |
| BuildItOmi | Arka 1.2 Max |
| Prime Intellect | INTELLECT-4 |
| InclusionAI | Ling 3.3 Flash, Ling 3.1 Flash, Ling 3.0 Flash Sante, Ling 3.0 Flash VL, Ling 3.0 Flash Fin, Ling 3.0 Flash, Ring-2.6-1T |
| Aleph Alpha | Kolibri 1 |
| ByteDance Seed | Seed 2.2 Turbo, Seed 2.1 Turbo, Seed 2.0 Code |
| Meituan | LongCat 2.0 |
| Kwaipilot | KAT-Coder-Pro V2.5 |
| Fireworks Research | Ember-1 |
| Inception | Mercury 3, Mercury 2.5 |
| Perceptron | Perceptron Mk1.5 |
| AionLabs | Aion 3.5, Aion 3.5 Mini |
| Nex AGI | Nex-N2.5-Pro, Nex-N2.5-Mini |
| PrismML | Ternary Bonsai 2 27B |
| Unbiased | Pareto 26.10, Pareto |
| Dots Studio | Dots3-Note Preview |
| Liquid AI | LFM2.5-2.6B |
| Inference.net | Schematron V2 Turbo, Schematron V2 Small |
| Upstage | Solar Pro 4, Solar Mini 4.5, Solar Mini 4, Solar Pro 3 |
| LLM360/MBZUAI | K2 Think |
| OpenAI (Audio) | Whisper |
| VNGRS | Kumru 7B |
| Trendyol | Trendyol LLM 8B T1 |
| WiroAI | WiroAI Turkish LLM 9B |
| Perplexity | Hydra 1 Flash |
| Moondream | Moondream 3.1 9B-A2B |
| Cognitive Computations & Venice | Dolphin Mistral 24B Venice Edition |
| huihui-ai | Huihui Qwen 3.8 27B Abliterated |

### Providers

01.AI · AI21 Labs · Alibaba Model Studio · Amazon Bedrock · Anthropic · Anyscale · Azure AI · Baseten · BroadNet Inference · BuildItOmi · Cerebras · Cloudflare Workers AI · Cohere · Deep Infra · DeepSeek · DropRouter · Featherless · Fireworks · Flatkey · Google AI Studio · Google Cloud Vertex AI · Groq · Hackrouter · Hetzner Inference API · Hugging Face Inference Providers · Hyperbolic · IBM watsonx.ai · InclusionAI · Inference.net · Kunavo · Lambda · MartLLM · Meta AI · MiniMax · Mistral AI · Modal · Moonshot AI · Nebius · NLP Cloud · Novita · NVIDIA NIM · OakLM · OpenAI · OpenCode Go · OpenRouter · OVHcloud AI Endpoints · Perplexity · RainDragon · Reka AI · Replicate · Runcrate · Sakana AI · SambaNova · Sarvam AI · Sber · Scaleway · Sidehop · SiliconFlow · Snowflake Cortex AI · Straitly · Synap by Linkrra · Tinker · Together AI · TrustedRouter · Upstage · Vora Compute · Wafer · xAI · Xiaomi MiMo · Yandex Cloud · Z.AI · Zhipu AI

## Structure

```
openmodels/
├── models/                       # Canonical model definitions (YAML)
├── providers/                    # Inference provider definitions (YAML)
├── mappings/                     # Provider-model mappings with pricing (YAML)
│   ├── anthropic/
│   ├── openai/
│   ├── together-ai/
│   └── ...
├── schemas/                      # JSON Schema definitions for validation
│   ├── model.schema.json
│   ├── provider.schema.json
│   └── mapping.schema.json
├── validate_registry.py          # Validate YAML, schemas, IDs, and references
├── check_hugging_face_routes.py  # Check provider routes against the public router
├── check_pricing_freshness.py    # Flag mappings due for review
├── test_hugging_face_routes.py   # Tests for provider and pricing checks
├── test_mapping_schema.py        # Tests for mapping limits and route restrictions
└── requirements.txt              # Python dependencies
```

## Contributing

You can add or update models, providers, and mappings in a pull request. The examples below follow one model from its registry entry to a provider's API. Reuse existing model and provider IDs when adding a new mapping.

### Quick Start

1. Fork this repository
2. Create a new branch for your changes
3. Add or update YAML files and cite public sources for the values you change
4. [Run validation locally](#running-validation-locally)
5. Open a pull request

### Adding a Model

Create `models/{model-id}.yaml`. This abridged example uses the [DeepSeek V4.1 Flash 1214 record](models/deepseek-v4-1-flash-1214.yaml) and the [release announcement](https://api-docs.deepseek.com/news/news261214/).

```yaml
# https://api-docs.deepseek.com/news/news261214/
id: deepseek-v4-1-flash-1214
name: DeepSeek V4.1 Flash 1214
description: DeepSeek's December 2026 checkpoint for coding agents and computer use.
capabilities: [chat, completion, function-calling, vision, code-generation, reasoning]
modalities: [text, image, code]
context_window: 1048576
licensing: mit
release_date: "2026-12-14"
created_at: "2026-12-14T00:00:00.000Z"
updated_at: "2026-12-15T00:00:00.000Z"
```

The [model schema](schemas/model.schema.json) requires `id`, `name`, `description`, `capabilities`, `modalities`, `context_window`, `licensing`, `created_at`, and `updated_at`.

Radar reads `release_date` (YYYY-MM-DD). Cite the developer's announcement or model card in a YAML comment and identify the checkpoint or preview the date covers. Omit the field when the date is unknown. Use `created_at` and `updated_at` for the registry entry's timestamps.

When documented, also record lifecycle, openness, weight availability, license URL, self-hosting support, or parameter counts using the optional model fields. Use `licensing: other` and `license_url` for a custom license.

#### Benchmark results (optional)

Add `benchmarks` to the model file when scores are published. Include the source, who reported the result, and any settings that affect the score. This example uses the [DeepSeek model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214).

```yaml
benchmarks:
  - benchmark: terminal-bench
    name: Terminal-Bench
    version: "4.1"
    category: coding
    score: 61.1
    unit: "%"
    reported_by: vendor          # vendor or independent
    source_name: DeepSeek
    source_url: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
    published_at: "2026-12-14"
    notes: "Evaluated with the Claude Code harness."
```

### Adding a Provider

Create `providers/{provider-id}.yaml`. This abridged [OakLM record](providers/oaklm.yaml) uses the provider's [API documentation](https://oaklm.com/docs) and [privacy policy](https://oaklm.com/privacy).

```yaml
id: oaklm
name: OakLM
description: >-
  Text-only inference API for DeepSeek, GLM, MiMo, Nemotron, and Qwen models.
  See the OakLM Privacy Policy at https://oaklm.com/privacy.
website: https://oaklm.com
api_documentation: https://oaklm.com/docs
pricing_url: https://oaklm.com/models
api_base_url: https://api.oaklm.com/v1
auth_type: bearer
regions: []
compatibility: openai
created_at: "2026-12-23T00:00:00.000Z"
updated_at: "2026-12-27T00:00:00.000Z"
```

The [provider schema](schemas/provider.schema.json) requires `id`, `name`, `description`, `website`, `api_documentation`, `pricing_url`, `api_base_url`, `auth_type`, `regions`, `compatibility`, `created_at`, and `updated_at`.

- Set `website` to the official public HTTPS page for the provider or inference product. Use a direct link without tracking parameters. Keep the SDK endpoint in `api_base_url`.
- Set `api_documentation` to the official HTTPS API reference or quickstart for the service. Use a direct link without tracking parameters.
- Set `pricing_url` to the official product pricing page, model price table or billing guide. A fragment such as `#pricing` can link directly to the relevant section. Keep per-model prices in the mappings.
- `auth_type` accepts `bearer`, `api-key`, `oauth2`, `basic`, or `none`.
- `compatibility` accepts `openai`, `anthropic`, `google`, `cohere`, or `custom`.
- Use `regions: []` when the provider's processing locations are unpublished. Use `global` only for documented global availability.
- When a privacy policy lists processing locations for the service as a whole, link it with `processing_policy_url`. Use the published country or region codes (`us`, `ca`, `kr`, `eu`, `in`) without inventing cloud zones. Keep `available_regions: []` on each mapping until the provider publishes model-specific locations. See [BroadNet](providers/broadnet.yaml).

### Adding a Mapping

Create `mappings/{provider-id}/{model-id}.yaml`. The [OakLM mapping](mappings/oaklm/deepseek-v4-1-flash-1214.yaml) records the provider's [prepaid rates](https://oaklm.com/models/deepseek-v4.1-flash-1214) and [output limit](https://oaklm.com/terms).

```yaml
# Source: https://oaklm.com/models/deepseek-v4.1-flash-1214 (checked 2026-12-28).
# Output limit: https://oaklm.com/terms (checked 2026-12-27).
model_id: deepseek-v4-1-flash-1214
provider_id: oaklm
provider_model_name: deepseek-v4.1-flash-1214
route_restrictions:
  text_only: true
  source_url: https://oaklm.com/models/deepseek-v4.1-flash-1214
  checked_at: "2026-12-28"
pricing:
  input_per_million: 0.018
  output_per_million: 0.09
  cache_read_per_million: 0.0015
  currency: USD
rate_limits:
  requests_per_minute: null
  tokens_per_minute: null
context_window_override: 1000000
maximum_output_tokens: 16384
available_regions: []
created_at: "2026-12-23T00:00:00.000Z"
updated_at: "2026-12-28T00:00:00.000Z"
```

The [mapping schema](schemas/mapping.schema.json) requires `model_id`, `provider_id`, `provider_model_name`, `pricing`, `rate_limits`, `available_regions`, `created_at`, and `updated_at`.

- Copy `provider_model_name` exactly as the provider expects it in API requests. It can differ from the registry's `model_id`.
- Set `context_window_override` when the provider confirms the route's context window, even if it equals the model default. See [Arka 1.2 Max on BuildItOmi](mappings/builditomi/arka-1-2-max.yaml). When only the model default is known, omit the field or set it to `null`.
- Use `maximum_input_tokens` for the provider's published input limit per request and `maximum_output_tokens` for its output limit per response. Cite the source for each known limit and enter a positive integer up to 10,000,000. See [Qwen3 on Infron](mappings/infron/qwen3-30b-a3b-instruct-2507.yaml).
- Omit each unpublished limit or set it to `null`. A context window alone does not establish either limit. Input and output must still fit within the shared context window.
- Both `requests_per_minute` and `tokens_per_minute` are required under `rate_limits`. Use positive integers or `null` for unpublished or account-specific limits.
- List only regions covered by the provider's `regions`. When the provider confirms a US or EU deployment for this model without specifying a zone, use `us` or `eu` respectively. Keep `available_regions: []` if the provider publishes no location for this model.

#### Route restrictions

Use the optional `route_restrictions` block for facts about a specific provider and API model ID. For example, [Synap by Linkrra](mappings/linkrra/deepseek-v4-1-flash-1214.yaml) lists the following [route](https://synap402.com/v1/models).

```yaml
route_restrictions:
  routing: partner
  text_only: true
  tool_calling: not_advertised
  source_url: https://synap402.com/v1/models
  checked_at: "2026-12-24"
```

Include a public HTTPS source, the quoted verification date and at least one documented fact. Omit unknown facts. On the next registry import, the block replaces the previous declaration in full. Remove it or set it to `null` to clear all restrictions. Recheck the evidence when the API ID changes.

- `partner` means a partner normally serves requests. Use `provider_with_partner_fallback` when a partner handles capacity overflow at the same base price.
- With `routing: partner`, include `partner_name` if the public source identifies the serving partner, as in [Dolphin on Linkrra](mappings/linkrra/dolphin-mistral-24b-venice-edition.yaml). Otherwise omit the name.
- For that fallback, put a provider-only cached input price in `provider_cache_read_per_million` in the mapping currency. Reserve `pricing.cache_read_per_million` for rates that also apply on the partner route.
- Set `text_only: true` only if both input and output are text only.
- For a route with its own endpoint, declare the exact HTTPS base URL in the provider’s `additional_api_base_urls` and select it with `route_restrictions.api_base_url`. See [GLM-5.4 on Mistral](mappings/mistral/glm-5-4.yaml). Other routes inherit the provider default. Access regions alone do not select an endpoint.
- Use `tool_calling: not_advertised` for an unlisted capability and `unsupported` for an explicit exclusion. Both exclude the route from searches requiring tools. Remove the restriction when the provider advertises support.

#### Additional billed input

Use `route_restrictions.extra_input_tokens_per_request` when a provider adds its own tokens and bills them at the regular input rate. Cite the public source and verification date in the same block. Enter a positive integer up to 10,000,000 in `tokens`. Choose the mode that matches the provider's wording.

| Mode | Example | Cost estimate |
| --- | --- | --- |
| `estimate` | [Nemotron 3 Super 120B on OakLM](mappings/oaklm/nemotron-3-super-120b.yaml) | Add about 2,000 tokens per request. |
| `up_to` | [Qwen 3.8 Flash on OakLM](mappings/oaklm/qwen3-8-flash.yaml) | Show a range from 0 to about 2,000 extra tokens per request. |

The calculator applies `pricing.input_per_million` to these tokens even when the entire prompt is cached. Budget searches use the upper estimate. Omit the field to remove the adjustment on the next import. Leave the per-million rates unchanged when only the token count changes.

### Extensible Pricing Model

For subscription services such as [OpenCode Go](providers/opencode-go.yaml), [Vora Compute](providers/vora.yaml) and [Featherless](providers/featherless.yaml), zero input and output rates denote usage included in the plan, not free API access. Document the subscription in the provider record.

The registry lists seven [Hugging Face mappings](mappings/hugging-face/), including [INTELLECT-4 served by Prime Intellect](mappings/hugging-face/intellect-4.yaml). For Hugging Face, put the publisher's Hub link in the model's `weights_url`.
Only add an API mapping when the exact repository and named serving partner
are live in the [router catalog](https://router.huggingface.co/v1/models).
Use the partner-pinned ID (`org/model:provider`), its USD prices per million
tokens and its served context. Downloadable files, account credits and a
dedicated endpoint that users must provision are not free shared inference.
See the [Hub API fields](https://huggingface.co/docs/inference-providers/en/hub-api).
Run `python3 check_hugging_face_routes.py` to check these mappings against the
live catalog. It does not make authenticated or billable inference requests.

The `pricing` object contains three required fields and six optional rates.

| Field | Description |
|-------|-------------|
| `input_per_million` | Price per 1M input tokens (required) |
| `output_per_million` | Price per 1M output tokens (required) |
| `currency` | ISO 4217 currency code (required) |
| `cache_write_per_million` | Price per 1M tokens written to cache |
| `cache_read_per_million` | Price per 1M tokens read from cache |
| `image_per_unit` | Price per image unit (vision models) |
| `audio_per_second` | Price per second of audio |
| `reasoning_tokens_per_million` | Price per 1M reasoning tokens |
| `search_grounding_per_query` | Price per search grounding query |

See the [extended pricing example](mappings/.example-extended-pricing.yaml) for additional fields.

### ID Format Rules

- Use **kebab-case** (lowercase letters, numbers, and hyphens only)
- Must be unique across all files of the same type
- Valid IDs include `deepseek-v3`, `together-ai`, and `gpt-5-4-mini`

### Validation

[Registry validation](validate_registry.py) checks YAML syntax, conformance to the JSON schemas, duplicate model and provider IDs, and references from mappings to models and providers.

### Running Validation Locally

Run these commands from the repository root with Python 3.11, the version used in CI.

```bash
python3 -m pip install -r requirements.txt
python3 validate_registry.py
python3 -m unittest discover -v
```

For v1.31.0, the validator checks **831 files**. These include 271 model records, 71 provider records, 488 mappings, and one [extended pricing example](mappings/.example-extended-pricing.yaml). The mapping count excludes this example.

```text
✅ **Validation Passed**

Validated 831 files successfully.
```

If validation fails, the report identifies the file, field, and rejected value. For example, a `context_window` of `-1000` violates the minimum of 1. Correct the YAML and run the validator again.

To find prices that may need review, run `python3 check_pricing_freshness.py --all-models`. This checks the age of registry records. Verify the rates against provider sources before updating them.

## Schemas

- [Model schema](schemas/model.schema.json) covers capabilities, context, licensing, lifecycle, and benchmarks.
- [Provider schema](schemas/provider.schema.json) covers the official website, API documentation, pricing page, API access, authentication, compatibility, and regions.
- [Mapping schema](schemas/mapping.schema.json) covers provider model IDs, prices, limits, and availability.

## GitHub Actions

The [Validate Registry workflow](.github/workflows/validate-registry.yml) runs on pull requests that change `models/**`, `providers/**`, `mappings/**`, `schemas/**`, `validate_registry.py`, or `requirements.txt`.

The workflow installs the Python dependencies and runs `validate_registry.py`. The result appears in the GitHub Actions job summary. For branches in this repository, the workflow also posts or updates a PR comment when permissions allow. Validation errors fail the check.

After a merge, the platform imports the registry in a separate step. Check the [live statistics](https://api.openmodels.run/api/stats) and the relevant model or provider page to confirm publication.

## API & Platform

Use the [OpenModels website](https://openmodels.run/) or REST API to compare providers and check latency and uptime where measurements are available.

| Task | Links |
|------|-------|
| Query the registry | [Swagger UI](https://api.openmodels.run/api/docs) · [OpenAPI specification](https://api.openmodels.run/api/docs/openapi.json) · [Live statistics](https://api.openmodels.run/api/stats) |
| Explore the catalog | [Models](https://openmodels.run/models) · [Providers](https://openmodels.run/providers) · [Compare models](https://openmodels.run/compare) |
| Track changes and availability | [Radar](https://openmodels.run/radar) · [Provider status](https://openmodels.run/status) · [Insights](https://openmodels.run/insights) |
| Read the documentation | [OpenModels Docs](https://docs.openmodels.run/) · [Documentation source](https://github.com/openmodelsrun/docs) |
| Contribute | [Registry repository](https://github.com/openmodelsrun/openmodels) · [Contribution guide](https://openmodels.run/contribute) |

## License

The `licensing` and optional `license_url` fields describe each model's license. See the publisher's terms for the specific model. This repository currently has no separate `LICENSE` file.
