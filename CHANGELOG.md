# Changelog

All notable changes to the OpenModels Registry will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Added published maximum output token counts to 184 mappings across 27 providers. [OpenRouter](mappings/openrouter/) limits require agreement across listed endpoints. [Hugging Face](mappings/hugging-face/) limits follow the serving partner named in each mapping.
- Set the [Kimi K3](mappings/moonshot/kimi-k3.yaml) context window on Moonshot to 1,048,576 tokens. The maximum completion shares that window with the input.
- Set the context window to 1,048,576 tokens on seven Gemini 3 routes each in [Google Cloud](mappings/google/) and [Google AI Studio](mappings/google-ai-studio/). [AI Studio](https://aistudio.google.com/docs/tokens#context-window) tracks output separately. [GPT-5 on Azure](mappings/azure-ai/gpt-5.yaml) has a 400,000-token window and accepts up to 272,000 input tokens.
- Recorded published input limits for 32 more mappings across Azure AI, Google Cloud Vertex AI, Google AI Studio, Mistral AI, OpenAI, OpenRouter and xAI. Each mapping cites the source. For [OpenRouter](mappings/openrouter/), every listed endpoint had to report the same prompt limit.
- The [mapping schema](schemas/mapping.schema.json) now accepts `maximum_input_tokens` for published input limits per request. [Infron](https://llm.onerouter.pro/v1/models) lists 163,840 for [DeepSeek R1-0528](mappings/infron/deepseek-r1.yaml) and 262,144 for [Qwen3 30B A3B Instruct 2507](mappings/infron/qwen3-30b-a3b-instruct-2507.yaml).
- [Grok 5 Beta](models/grok-5-beta.yaml) is available to selected enterprise teams through the [xAI Responses API](mappings/xai/grok-5-beta.yaml). The mapping lists beta prices for prompts below 256,000 tokens. At or above that threshold all three rates double for the entire request.
- [Xing4.1 Flash](models/xing-4-1-flash.yaml) adds Apache 2.0 weights for self-hosting, separate from Xing4.1 Preview.
- [Kimi K3.2 Flash](models/kimi-k3-2-flash.yaml) now has metered routes on [Moonshot AI](mappings/moonshot/kimi-k3-2-flash.yaml) and [OpenRouter](mappings/openrouter/kimi-k3-2-flash.yaml) alongside MartLLM and OpenCode Go.
- BroadNet Inference now lists five service-wide processing locations and links to its privacy policy. Individual model regions remain undisclosed.
- All 72 providers now include a required `pricing_url` linking to their official pricing information.
- All 72 providers now have a required `api_documentation` field linking to an official API reference or quickstart.
- All 72 providers now include a required `website` link to their official public page, separate from `api_base_url`.

## [1.31.0] - 2026-12-29

The registry contains **271 models, 71 providers, and 488 mappings**. This release adds three providers and 25 mappings for existing models. The active catalog lists 484 routes and excludes four mappings for the deprecated [Gemini 4 Argon](models/gemini-4-argon.yaml).

### Added

- [Flatkey](providers/flatkey.yaml) with [11 mappings](mappings/flatkey/), [MartLLM](providers/martllm.yaml) with [9](mappings/martllm/), and [DropRouter](providers/droprouter.yaml) with [5](mappings/droprouter/). All 25 routes use partners. See [GLM-5.4](README.md#overview) for a comparison of their API model IDs and context limits.

### Changed

- Updated the [Qwen4-35B-A3B mapping on Vora Compute](mappings/vora/qwen4-35b-a3b.yaml) to a 1,048,576-token context window and a 131,072-token response limit.
- Refreshed prices for all eight [OakLM mappings](mappings/oaklm/) and updated the [DeepSeek V4.1 Flash 1214 example](README.md#adding-a-mapping).

## [1.30.0] - 2026-12-27

The registry contains **271 models, 68 providers, and 463 mappings**. Since v1.29.0, contributors added 62 mappings and removed 37, a net increase of 25.

### Added

- [Arka 1.2 Max on BuildItOmi](mappings/builditomi/arka-1-2-max.yaml). The provider confirms a 262,144-token window shared by the request and response, with a separate limit of 65,536 output tokens.
- [Ling 3.3 Flash on DeepInfra](mappings/deepinfra/ling-3-3-flash.yaml) and INTELLECT-4 on [Hugging Face](mappings/hugging-face/intellect-4.yaml) and [OpenRouter](mappings/openrouter/intellect-4.yaml).
- [TrustedRouter](mappings/trustedrouter/) with 48 mappings and [Hackrouter](mappings/hackrouter/) with GLM-5.3-Flash and Kimi K3.1 Pro. The [DeepSeek V4 Pro rates on TrustedRouter](mappings/trustedrouter/deepseek-v4-pro.yaml) apply to DeepInfra. The DeepSeek route can return V4.1 Flash instead.
- [Muse Glimmer 1.5 on Vora Compute](mappings/vora/muse-glimmer-1-5.yaml) with a 1,048,576-token context and 32,768-token output limit under the paid subscription.
- Seven more [OakLM mappings](mappings/oaklm/) and [additional billed input](README.md#additional-billed-input) per request. OakLM bills about 2,000 extra tokens for Nemotron 3 Super 120B and up to about 2,000 for GLM-5.3-Flash, MiMo-V2.6-Flash, and Qwen 3.8 Flash.

### Changed

- Updated prices and response limits on OakLM and the [OpenRouter rates for DeepSeek V4.1 Flash 1214](mappings/openrouter/deepseek-v4-1-flash-1214.yaml).
- Recorded the European API endpoint for [GLM-5.4 on Mistral](mappings/mistral/glm-5-4.yaml) and identified Venice as the partner serving [Dolphin on Synap by Linkrra](mappings/linkrra/dolphin-mistral-24b-venice-edition.yaml) in text-only mode. Four mappings now expose their response limits in `maximum_output_tokens`.
- Corrected the DeepInfra ID and standard rates for [Gemma 4 31B](mappings/deepinfra/gemma-4.yaml). Updated the paid OpenRouter IDs, rates and context limits for [Nemotron 3 Ultra](mappings/openrouter/nemotron-3-ultra.yaml) and [MiniMax M3.1 Flash](mappings/openrouter/minimax-m3-1-flash.yaml). MiniMax estimates use list rates. The model page explains its off-peak discount.

### Removed

- Removed 37 obsolete mappings after checking public catalogs and provider notices on December 24. These covered 32 OpenRouter routes, two each on Cerebras and DeepInfra, and one on Novita. All previous model and provider records remain available.

## [1.29.0] - 2026-12-24

The registry now contains **268 models, 65 providers, and 438 mappings**. Compared with v1.28.0, that is 15 more models, five more providers, and 58 more mappings.

### Added

- Five providers with 31 mappings between them. [Sidehop](mappings/sidehop/) adds 17, [Wafer](mappings/wafer/) nine, and [Kunavo](mappings/kunavo/) three. [OakLM](mappings/oaklm/deepseek-v4-1-flash-1214.yaml) serves DeepSeek V4.1 Flash 1214. [OpenCode Go](mappings/opencode-go/kimi-k3-2-flash.yaml) offers Kimi K3.2 Flash by subscription.
- Claude Opus 5.6, Claude Sonnet 5.6, Gemini Helium, Kimi K3.2 Flash, Mistral 5 Flash Preview, Mistral 5 Nano Preview, Muse Glimmer 1.5, Hy4.1 Flash, Hydra 1 Flash, and Seed 2.2 Turbo.
- [DeepSeek V4.1 Flash 1214](https://api-docs.deepseek.com/news/news261214/) with a separate model ID and reported benchmarks, plus [DeepSeek V4 Flash 0731](models/deepseek-v4-flash-0731.yaml).
- [Qwen3 Embedding 0.6B](models/qwen3-embedding-0-6b.yaml) with a 16,384-token input limit on [Synap by Linkrra](mappings/linkrra/qwen3-embedding-0-6b.yaml).
- [Nemotron-Labs Cascade-3 30B-A3B](models/nemotron-labs-cascade-3-30b-a3b.yaml) and [Nemotron-Labs Dory 2.0 4B](models/nemotron-labs-dory-2-0-4b.yaml). Dory has downloadable weights for self-hosting and no hosted API mapping.
- Two optional fields in the [mapping schema](schemas/mapping.schema.json). `maximum_output_tokens` records the provider's response limit. [`route_restrictions`](README.md#route-restrictions) records partner routing, text-only access, tool availability, and provider-only cache pricing with a dated source. Eight Synap mappings include these restrictions.

### Changed

- DeepSeek's [direct `deepseek-flash` route](mappings/deepseek/deepseek-v4-1-flash-1214.yaml) now points to 1214. The [1017 checkpoint](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) keeps its original registry ID and third-party mappings.
- Updated [OakLM's prepaid rates](mappings/oaklm/deepseek-v4-1-flash-1214.yaml) and recorded the 8,192-token response limit. Updated [Synap pricing](mappings/linkrra/) and clarified how [Vora Compute](mappings/vora/qwen4-35b-a3b.yaml) applies Standard concurrency limits to individual accounts and Teams.
- Linked the published weights for [GLM-5.4](models/glm-5-4.yaml).

## [1.28.0] - 2026-12-12

### Added

- [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), with the direct OpenAI API route and standard text pricing.
- [Muse Ember 1.1](https://dev.meta.ai/docs/muse-ember), with the Meta Model API route and published standard prices rather than the temporary launch promotion.
- [Kakao Kanana-2-o-1.3B](https://huggingface.co/kakaocorp/kanana-2-o-1.3b), with downloadable weights and the custom Kanana license. No hosted inference route is listed.

## [1.27.0] - 2026-12-08

### Added

- [Hetzner Inference API](https://www.hetzner.com/ai/inference-api/): three metered EU routes for GLM 5.3, GLM 5.3 Flash and Kolibri 1.
- Three [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/models/) routes for DeepSeek V4.1 Flash, GLM 5.3 and Llama 3.3 70B. Expanded region validation to accept the EU-wide routing designation.

## [1.26.2] - 2026-12-08

### Fixed

- Corrected the 13 Hugging Face connections: removed ten unconfirmed routes and
  replaced three with paid, provider-pinned routes for Qwen3-32B (DeepInfra),
  Llama 4 Maverick (Parasail), and Kimi K2.7 Code (CoreWeave). Model weight links
  are now separate from hosted API offers. See the [official route list](https://router.huggingface.co/v1/models).
- Qwen3-32B via DeepInfra is **$0.08 / $0.28**, Llama 4 Maverick via Parasail
  is **$0.35 / $1.00**, and Kimi K2.7 Code via CoreWeave is **$0.60 / $3.00**
  per million input and output tokens. AlemLLM and ISSAI KazLLM 1.0 70B no
  longer list a free Hugging Face API.

## [1.26.1] - 2026-12-08

### Changed

- Backfilled developer-documented release dates for 17 existing November models. The date is for the listed public model, checkpoint or named preview, not the registry import: Olala mini's model card specifies November 19; Gemini 4 Carbon's public Gemini API release was November 10.

## [1.26.0] - 2026-12-05

### Added
- **Qwen4-35B-A3B**, with Apache 2.0 weights, native 1,048,576-token context, and Alibaba Model Studio Singapore and OpenRouter connections. Both list **$0.06 input / $0.36 output / $0.003 cached input** per million tokens. The direct Alibaba endpoint has a 1,000,000-token limit. [Weights](https://huggingface.co/Qwen/Qwen4-35B-A3B), [Alibaba documentation](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b), [OpenRouter catalog](https://openrouter.ai/api/v1/models).
- **Solar Mini 4.5** on Upstage and OpenRouter. The registry records **$0.10 input / $0.40 output / $0.01 cached input** per million tokens at list price; the 90% launch discount ends December 15, 2026 (UTC). The Upstage provider now uses the documented API base URL. [Upstage model card](https://console.upstage.ai/ko/docs/models/solar-mini-4-5), [announcement](https://www.upstage.ai/blog/en/solar-mini-4-5).
- **Xing4.1 Preview**, with Apache 2.0 weights and a documented TeleAI API. Alibaba Model Studio China's CNY tariff is described on the card, not included in USD comparisons. [Weights](https://huggingface.co/XingChen-AGI/Xing4.1-Preview), [API](https://github.com/XingChen-AGI/Xing4.1-Preview#quick-start), [China pricing](https://help.aliyun.com/zh/model-studio/xing-4-1-preview-by-xing).
- **Mistral Cloud** connection for **GLM-5.4**. The EU endpoint charges **$1.54 input / $4.84 output / $0.154 cached input** per million tokens, including the 10% regional surcharge on Mistral's list prices. [Mistral announcement](https://mistral.ai/news/glm-5-4/), [regional billing](https://docs.mistral.ai/inference/regional-inference#pricing).

### Changed
- Marked **Gemini 4 Argon** as deprecated. On December 15, 2026, Google will remove Argon from AI Studio and route its Gemini API ID to Gemini 4 Carbon at Carbon rates. Existing provider mappings and tariffs are retained for now. [Google deprecations](https://aistudio.google.com/docs/deprecations#gemini-4-models).

Total coverage: **246 models, 57 providers, 344 mappings**, excluding the hidden pricing example.

## [1.25.0] - 2026-12-03

### Added
- **MiniMax M4**, a multimodal model with a 1M-token context window and text, image, and video input. MiniMax and OpenRouter both list **$0.80 input / $3.10 output / $0.05 cached input** per million tokens. Downloadable weights are announced but not yet published. [MiniMax announcement](https://www.minimax.io/blog/m4), [MiniMax pricing](https://platform.minimax.io/docs/pricing/overview), [OpenRouter catalog](https://openrouter.ai/api/v1/models).
- **Straitly** provider and 11 model connections from [community PR #15](https://github.com/openmodelsrun/openmodels/pull/15). Total coverage: **243 models, 57 providers, 339 mappings**, excluding the hidden pricing example.

## [1.24.0] - 2026-12-02

### Added
- **Amazon Ergo 1.0**, an open-weight 1.1T / 55B-active text model with 1,048,576 context tokens and up to 131,072 output tokens on Bedrock. Added Bedrock Global and OpenRouter at **$1 input / $3 output / $0.03 cache read** per million tokens, with **$1.25 cache writes** for the Bedrock 30-minute tier. The separate US rate is documented, and Turbo remains limited preview. [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html), [weights](https://huggingface.co/Amazon-FMR/Ergo), [license](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md).
- **GLM-5.4** connections on the international **Z.AI** Model API and OpenRouter, at **$1.40 input / $4.40 output / $0.26 cache read** per million. The canonical model ID and the separate Zhipu BigModel provider are unchanged. [Z.AI pricing](https://docs.z.ai/guides/overview/pricing), [OpenRouter catalog](https://openrouter.ai/api/v1/models).
- **Amazon Bedrock Global** connections for **GPT-6.2 Astra**, **GPT-6.2 Sol**, and **Claude Fable 5.2**, including documented cache prices. The OpenAI rates are Standard for up to 272K input tokens; other tiers and the long-context rates are not folded into the standard row. [Astra](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-2-astra.html), [Sol](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-2-sol.html), [Fable](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html).

### Changed
- **Gemini 4 Argon and Carbon** now list **$4 input / $20 output / $0.20 cache read** per million on Google AI Studio and OpenRouter. The Google Standard change took effect December 1; separately priced Batch, Flex, and Priority tiers are not substituted. [Google pricing](https://aistudio.google.com/docs/pricing), [OpenRouter catalog](https://openrouter.ai/api/v1/models).
- Retired the **Gemini 2.5 Pro and Flash** connections on Google AI Studio and Vertex AI, retaining the canonical model IDs. Vertex AI retired both October 20. As of December 1, the old Gemini API IDs route to **Gemini 3.8 Flash** and **Gemini 3.5 Flash-Lite**, respectively. [Gemini API deprecations](https://aistudio.google.com/docs/deprecations), [Vertex AI lifecycle](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions).
- Model files can record optional release, lifecycle, weight, license, and parameter metadata. Total coverage: **242 models, 56 providers, 326 mappings**, excluding the hidden pricing example.

## [1.23.1] - 2026-11-24

### Changed
- **Kimi K3.1 Pro** now records its published [downloadable weights](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) and [Kimi K3.1-Pro License](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE). The custom license is not classified as MIT; Moonshot API prices are unchanged.
- **Mistral Large 4** now reflects November 5 general availability, published weights, and 52B active parameters. Updated Mistral and OpenRouter to **$0.70 input / $2.10 output / $0.07 cached input** per million tokens. The OpenRouter feed now lists a 1,048,576-token context. Existing model and mapping IDs are preserved. [Mistral model](https://docs.mistral.ai/models/mistral-large-4-0), [pricing](https://docs.mistral.ai/inference/pricing?currency=usd), [OpenRouter feed](https://openrouter.ai/api/v1/models).

## [1.23.0] - 2026-11-24

### Added
- **GPT-6.2 Astra**, **GPT-6.2 Sol**, **Claude Fable 5.2**, **Gemini 4 Neon**, **Gemini 4 Hydrogen**, **Gemini 4 Carbon**, **Qwen4-Max**, and **Muse Ember**, with direct and OpenRouter connections. Source URLs and pricing conditions are recorded in the YAML files.
- **Hy4**, **Hy4 Flash**, **Inkling 2 Mini**, and **Inkling 2 Small**, with their documented weight licenses and OpenRouter connections. Hy4 is distinct from the previously listed preview; non-promotional prices are documented separately from the advertised offers.
- **Olala v1.0 mini 7A1B** and its **OVHcloud AI Endpoints** connection, currently shown as free by OVHcloud with request quotas.
- **Aion 1.0 Instruct 2.3B**, **GLM-5.4**, **MAI Code 2**, and **MAI Code 2 Flash** as model records without public pay-as-you-go mappings. The records distinguish local weights, product access, and limited preview access.

### Changed
- Added Singapore to the Alibaba Model Studio provider record to show the region for the Qwen4-Max international tariff. Gemini 4 Carbon's current Google rates are introductory through November 30, with the December 1 standard rates documented.
- Total coverage: **241 models, 55 providers, 323 mappings**, excluding the hidden pricing example.

## [1.22.0] - 2026-10-27

### Added
- **GPT-6.1 Terra**, released October 26, 2026, with text/image input, text output, reasoning, tool use and a 1,050,000-token context. Maximum output is 128,000 tokens; tool calling requires the Responses API. No audio/video, fine-tuning support or benchmark scores are inferred. [Official model documentation](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [release changelog](https://developers.openai.com/api/docs/changelog).
- Direct OpenAI connection `gpt-6.1-terra` with Standard short-context prices of **$1 input / $5 output / $0.05 cache read / $1.25 cache write** per million tokens. The mapping documents the 272K long-context threshold, 30-minute versus 12-hour cache writes, Batch/Flex discounts, Fast mode and regional premiums. Account-specific RPM/TPM remain null. [Official pricing](https://developers.openai.com/api/docs/pricing).
- Total coverage: **224 models, 54 providers, 302 mappings**, excluding the hidden pricing example and including the previously merged Raindragon provider and its two connections.

## [1.21.1] - 2026-10-24

### Fixed
- Updated Sber's API base URL to `https://api.giga.chat/v1` and documented OAuth 2.0, account-specific access and RUB tariffs. [Official API model catalog](https://developers.sber.ru/docs/ru/gigachat/models/main), [API release history](https://developers.sber.ru/docs/ru/gigachat/changelog), [tariffs](https://developers.sber.ru/docs/ru/gigachat/tariffs/legal-tariffs).
- Removed the unconfirmed `GigaChat-Lightning` and `GigaChat-Ultra` hosted mappings and their unsupported USD prices and RPM/TPM limits. The open-weight GigaChat 3.1 model records remain unchanged. The documented `GigaChat-3-Ultra` endpoint is a different listing available to individual Freemium users, not a justification for a paid 3.1 mapping. [Official Ultra documentation](https://developers.sber.ru/docs/ru/gigachat/models/gigachat-3-ultra).
- Coverage is now **223 models, 53 providers, 299 mappings**, excluding the hidden pricing example. No RUB-to-USD conversion or unsupported hosted offer is fabricated.

## [1.21.0] - 2026-10-23

### Added
- **Kimi K3.1 Pro** with the documented Moonshot API identifier `kimi-k3.1-pro`, text/image/video input, tool use, reasoning and a 1,048,576-token context. Standard rates are **$2 input / $10 output / $0.20 cached input** per million tokens. Default five-minute cache writes cost $2; the separately documented one-hour tier is $4. Highspeed uses a distinct $4 / $20 endpoint and is not substituted for the standard mapping. Weights are announced for November 4; their exact license remains unpublished (`other`). [Moonshot guide](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart), [pricing](https://platform.kimi.ai/docs/pricing/chat).
- **Recursive Flint**, an Apache 2.0 coding and reasoning MoE with 39.8B total / approximately 2.5B active parameters. Its current checkpoint and OpenRouter deployment configure 262,144 tokens; the developer's larger 512K claim is documented separately. Added the currently free `recursive/flint-v1.0:free` connection. [Model card](https://huggingface.co/RecursiveSI/flint), [developer announcement](https://recursive.com/updates/introducing-recursive-flint), [OpenRouter feed](https://openrouter.ai/api/v1/models).
- **Ling 3.0 Flash Sante**, the healthcare-focused 124B / 5.1B-active MoE with MIT weights and 262,144-token context. Preserved its September 4 hosted-release date; the later weight publication is not a new API launch. Added Novita at $0.075 input / $0.22 output / $0.015 cached input. [Model card](https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante), [original hosted announcement](https://vercel.com/changelog/ling-3-0-flash-sante-is-now-available-on-ai-gateway-for-free), [Novita feed](https://api.novita.ai/v3/openai/models).
- **Tencent WeVisOne-VL 2B and 4B**, Apache 2.0 vision-language checkpoints for detection, OCR, grounding, segmentation and matting. The 262,144-token field describes their text-backbone configuration. No hosted mappings or token prices are invented for these self-hosted releases. [Tencent repository](https://github.com/Tencent/WeVisOne-VL).
- Four new mappings in total: Kimi on Moonshot, Flint on OpenRouter, and both Ling models on Novita. Unknown or account-specific limits remain null.

### Changed
- Updated the existing **Ling 3.1 Flash** record to reflect its published MIT weights and advertised 1M context. Its released configuration and checked hosted limits remain 262,144 and are preserved in provider overrides. The OpenRouter promotional zero price is replaced with the current **$0.075 / $0.225 / $0.015** input/output/cache-read rates. Novita is separately priced at **$0.30 / $0.90 / $0.06**. [Official card](https://huggingface.co/inclusionAI/Ling-3.1-flash).
- No distinct Ling 3.1 Flash **1019** record is created: the checked official model card and provider feeds do not identify a separately addressable checkpoint. Existing Ling URLs are preserved.
- Total coverage: **223 models, 53 providers, 301 mappings**, excluding the hidden pricing example.

## [1.20.0] - 2026-10-21

### Added
- **Synap by Linkrra** and three provider mappings from [community PR #9](https://github.com/openmodelsrun/openmodels/pull/9): GPT-OSS 20B ($0.017 / $0.085 per million input/output tokens, 32,768 context), Gemma 4 26B A4B ($0.04 / $0.21, 131,072 context), and Qwen3 Coder 30B A3B ($0.0675 / $0.27, 32,768 context). Prices and served limits were checked against the [public provider feed](https://pool.linkrra.com/v1/models) on October 21. Plan-specific rate limits remain null.
- **Qwen3 Coder 30B A3B Instruct** as a distinct canonical model: 30.5B total / 3.3B active parameters, Apache 2.0, native 262,144-token context extendable to 1M with YaRN. The Linkrra mapping preserves its smaller served limit. [Qwen model card](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct).

### Fixed
- Corrected the existing **Gemma 4 26B** description from dense to **26B A4B MoE**, with 25.2B total and 3.8B active parameters. Its canonical text/image capabilities are distinct from Linkrra's text-only deployment. [Google model card](https://huggingface.co/google/gemma-4-26B-A4B-it).

### Changed
- Documented Linkrra-reported MXFP4 / AWQ 4-bit weights, Gemma's text-only input, the current outage forwarding caveat, and the provider's [data handling policy](https://synap.linkrra.com/privacy). Listing does not certify zero retention or exclusively local request handling. Brokered models and router aliases remain excluded.
- Total coverage: **218 models, 53 providers, 297 mappings**, excluding the hidden pricing example.

## [1.19.0] - 2026-10-20

### Added
- **MiniMax M3.1 Flash**, **Mercury 3**, and **Xing4.0-29B-A4B**, verified against developer documentation and model cards. MiniMax's weights remain unreleased; Xing retains its September 17 release date and Apache 2.0 license.
- Five provider mappings: MiniMax M3.1 Flash on MiniMax and OpenRouter, Mercury 3 and Xing4.0 on OpenRouter, and DeepSeek V4.1 Flash 1017 on the direct DeepSeek API. Unknown rate limits remain null.
- MiniMax's direct price is $0.15 input / $0.60 output / $0.015 cached input per million tokens. Mercury 3 uses its current $0.10 / $0.35 / $0.01 launch rates, with the announced $0.20 / $0.70 standard rates documented separately. OpenRouter's free MiniMax and Xing endpoints are not promises of permanent or unlimited free access. [MiniMax](https://www.minimax.io/blog/minimax-m31f), [Inception](https://www.inceptionlabs.ai/blog/introducing-mercury-3), [OpenRouter catalog](https://openrouter.ai/api/v1/models).

### Changed
- Updated **DeepSeek V4.1 Flash** to the **1017** checkpoint and verified its MIT license. Both mappings record peak prices of $0.30 / $1.20 / $0.006; the lower $0.15 / $0.60 / $0.003 off-peak rates are documented because the schema cannot represent timed pricing. [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/).
- Promoted **Pareto 26.10** from preview to the October 15 stable release and changed its OpenRouter API identifier to `unbiased/pareto-26.10`. Its $0.80 / $3.20 / $0.03 pricing is unchanged. [Unbiased changelog](https://unbiased.ai/changelog/).
- Kept existing DeepSeek and Pareto registry IDs and initial release dates to preserve page URLs, favorites, and price-history continuity; descriptions identify the checkpoint and GA dates.
- Updated MiniMax's OpenAI-compatible base URL to `https://api.minimax.io/v1`, as documented by the provider.
- Total coverage: **217 models, 52 providers, 294 mappings**, excluding the hidden pricing example. No other models are added.

## [1.18.0] - 2026-10-16

### Added
- **Muse Wonder**, **Muse Wonder Full**, **Muse Spark Open**, **Nemotron 3.5 Super VL**, **Nemotron 3.5 Bolt 74B-A9B 24GB**, and **Moondream 3.1 9B-A2B**, checked against official model documentation. Moondream retains its July 7 release date; its October OpenRouter listing is not a new model release.
- Seven provider mappings: Gemini 4 Argon on Google AI Studio and OpenRouter; Muse Wonder on Meta Model API and OpenRouter; Muse Spark Open, Nemotron 3.5 Super VL, and Moondream 3.1 on OpenRouter. Rates, cache prices, and endpoint IDs were verified on October 16. Unpublished or account-specific rate limits remain null.
- Wonder Full is subscription-only in Muse Code; Bolt is available for self-hosting. Neither receives a fabricated token price or hosted API mapping. Step 5 Preview and LFM2.5-24B-A2B are intentionally excluded.

### Changed
- Gemini 4 Argon now reflects general API availability since October 13 and its unified 1,048,576-token window. Standard rates are **$2 input / $10 output / $0.10 cached input** per million tokens through November 30. Google's announced December 1 rates are $4 / $20 / $0.20; they are documented, not prematurely applied. [Google pricing](https://ai.google.dev/gemini-api/docs/pricing).
- Meta's provider metadata now uses the authenticated OpenAI-compatible `https://api.meta.ai/v1` endpoint. Wonder's Standard pricing is $4 / $20, with $0.20 cached input. [Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits).
- Nemotron Super VL's OpenRouter mapping preserves the currently advertised top-provider context limit of 262,144 tokens, distinct from the canonical 1M model context. [OpenRouter catalog](https://openrouter.ai/api/v1/models).
- Total coverage: **214 models, 52 providers, 289 mappings**. Counts exclude the hidden extended-pricing example, which is validated as documentation but not ingested as a live connection.

## [1.17.0] - 2026-10-08

### Added
- **Claude Haiku 5.5** - Anthropic's fastest, lowest-cost Claude 5.5 model, released 2026-10-07, with adaptive thinking, a 1M-token context window, and 128K max output. The direct Anthropic mapping records $0.10 / $0.50 per million input/output tokens, $0.125 cache writes, and $0.01 cache reads for prompts up to 100K tokens. Longer prompts cost $0.50 / $2.50; this is noted in the mapping because the schema has a single price tier. [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing).

### Fixed
- Anthropic mappings now match the official pricing table. Claude Fable 5 is $10 / $50 (was $15 / $75), and Claude Opus 4.6 and Opus 4.7 are $5 / $25 (were $15 / $75). Five-minute cache writes are corrected for Claude Haiku 4.5 ($1.25), Sonnet 4.5 and Sonnet 4.6 ($3.75), Fable 5 ($12.50), and Opus 4.6 / 4.7 ($6.25). Cache reads are corrected for Claude Sonnet 5.5 ($0.10) and Fable 5 ($1.00).

### Changed
- Total coverage: 208 models · 52 providers · 283 mappings.

## [1.16.1] - 2026-10-06

### Removed
- **Apodex 1.1 Mini**, **AstaBrief 8B**, and **Index-Translate 2B / 9B / 35B-A3B Preview**, together with the Apodex OpenRouter mapping. The registry focuses on major, verified releases: Apodex was only listed through a free OpenRouter endpoint with no published developer details, and the AstaBrief and Index-Translate entries had no hosted providers or pricing.

### Changed
- **Ling 3.1 Flash** licensing is now `other` instead of `proprietary`, matching other Ling releases whose license is not yet published.
- Total coverage: 207 models · 52 providers · 282 mappings.

## [1.16.0] - 2026-10-06

### Added
- **Mistral Large 4** - public-preview multimodal model with 1M advertised context, 1.05T total and 49B active parameters. Direct Mistral and OpenRouter mappings use current discounted pricing of $0.68 / $2.09 per million input/output tokens, plus $0.07 cached input. OpenRouter's 524,288-token context is recorded as an override. Weights and exact license remain pending (`licensing: other`). [Mistral documentation](https://docs.mistral.ai/models/mistral-large-4-0).
- **Ling 3.1 Flash**, **Apodex 1.1 Mini**, and **Pareto 26.10 Preview**, with mappings checked against the [OpenRouter model catalog](https://openrouter.ai/api/v1/models). Ling and Apodex are currently zero-priced; this does not promise permanent free access.
- **Kolibri 1** from Aleph Alpha, **AstaBrief 8B** from Ai2, and **Index-Translate 2B / 9B / 35B-A3B Preview** from Bilibili. Canonical entries use official model cards and configuration files; no hosted mappings are added for these five entries.

### Changed
- Mapping RPM/TPM values can be `null` when unpublished or account-specific. New mappings use unknown values rather than borrowing limits from another model or account tier. Consumers should handle `null` before ingesting this release.
- Total coverage: 212 models · 52 providers · 283 mappings.

## [1.15.0] - 2026-10-01

### Added
- **Benchmarks field** — model files accept an optional `benchmarks` list. Each entry names the benchmark, score, unit, who reported it (`vendor` or `independent`) and the source URL. Scores are copied from the cited source; estimates are not accepted.
- **Benchmark results for 17 models** (47 results):
  - Anthropic's published table for Claude Opus 5.5, Claude Fable 5.1 and Claude Opus 5 (Terminal-Bench 4.0, FrontierCode 1.1, CursorBench 4.0, GDPval-AA 2.1, AutomationBench, Humanity's Last Exam, Terminal-Bench-Science 0.1, OSWorld 2.1, Chartography).
  - Google-reported results for Gemini 4 Argon (DeepSWE 1.1, AutomationBench, LVBench, CWE-bench).
  - Poolside-reported Terminal-Bench 2.1 for Laguna S 2.1.
  - Artificial Analysis Intelligence Index (independent) for 16 models, as listed on 2026-10-01.

## [1.14.0] - 2026-10-01

### Added
- **New vendors** — ByteDance Seed (**Seed 2.1 Turbo**, **Seed 2.0 Code**), Meituan (**LongCat 2.0**), Kwaipilot (**KAT-Coder-Pro V2.5**), Fireworks Research (**Ember-1**), Inception (**Mercury 2.5**), Perceptron (**Perceptron Mk1.5**), AionLabs (**Aion 3.5**, **Aion 3.5 Mini**), Nex AGI (**Nex-N2.5-Pro**, **Nex-N2.5-Mini**), PrismML (**Ternary Bonsai 2 27B**), Unbiased (**Pareto**), Dots Studio (**Dots3-Note Preview**), Liquid AI (**LFM2.5-2.6B**), and Inference.net (**Schematron V2 Turbo**, **Schematron V2 Small**).
- **InclusionAI Ling 3.0** — **Ling 3.0 Flash**, **Ling 3.0 Flash VL**, and **Ling 3.0 Flash Fin**.
- **Tencent** — the generally available **Hy3** and the **Hy-MT2** translation family (1.8B, 7B, 30B-A3B).
- All 24 models ship with OpenRouter mappings at the publicly listed per-token and cache-read pricing. Dots3-Note Preview and LFM2.5-2.6B are listed only as free endpoints. `country` is omitted where the vendor's origin is not confirmed, and open-weight entries use `licensing: other` until the exact license is confirmed.

### Changed
- Total coverage: 203 models · 52 providers · 278 mappings.

## [1.13.0] - 2026-10-01

### Added
- **Claude Opus 5.5 and Claude Sonnet 5.5** — Anthropic's current Opus and Sonnet models with 1M context and 128K max output. Added canonical models plus direct Anthropic mappings at $4 / $20 and $2 / $10 per 1M input/output tokens, with cache pricing.
- **GPT-6 Sol, GPT-6.1 Sol, and GPT-6 Luna** — the rest of OpenAI's GPT-6 series below GPT-6 Astra, each with 1,050,000-token context. Added direct OpenAI mappings at $2 / $10 (Sol and 6.1 Sol) and $0.10 / $0.50 (Luna), with cache pricing.
- **Gemini 4 Argon** — Google's top-tier Gemini 4 model, announced October 1 with access limited to selected cybersecurity organizations. Added the canonical model only: no public API model ID or general availability yet, and the input context window is recorded as 1M pending official documentation.
- **Gemini 3.8 Flash** — Google's most intelligent Flash model. Added Google (Vertex AI) and Google AI Studio mappings at $0.75 / $3.75.
- **Grok 4.7** — xAI's flagship successor to Grok 4.6. Added xAI and OpenRouter mappings at $2 / $6.
- **DeepSeek V4.1 Flash**, **Muse Spark 1.2**, **Muse Spark 1.3**, **Muse Glimmer 30B**, **MiMo-V2.6-Pro**, **MiMo-V2.6-Flash**, **GLM-5.3-Prime**, **GLM-5.3-FlashX**, **Qwen 3.8 Max Prime**, **Qwen 3.8 Omni Flash**, **Qwen 3.7 Flash**, **Sakana Fugu Ultra v2**, **Sakana Fugu Max**, **Sakana Namazu**, **Solar Pro 4**, **Solar Mini 4**, **Nemotron 3.5 Lightning**, **Inkling Small**, **Laguna S 2.1**, and **Laguna XS 2.1** — added canonical models with OpenRouter mappings at the publicly listed per-token and cache-read pricing. Open-weight entries use `licensing: other` until the exact license is confirmed.

### Changed
- Total coverage: 179 models · 52 providers · 254 mappings.

## [1.12.0] - 2026-09-04

### Added
- **GPT-6 Astra** — OpenAI's latest frontier model for complex reasoning, coding, computer use, browsing, research, and document-heavy work. Added the canonical model plus the direct OpenAI mapping at $10 / $50 per 1M input/output tokens, with 1,050,000-token context and cache pricing.

### Changed
- Total coverage: 151 models · 52 providers · 224 mappings.

## [1.11.1] - 2026-09-02

### Added
- **Claude Fable 5.1** — Anthropic's latest generally available Fable model for demanding reasoning, long-horizon agentic work, ambitious coding projects, multistep research, and document-heavy analysis. Added the canonical model plus the direct Anthropic mapping at $10 / $50 per 1M input/output tokens, with 1M context and 128K max output documented in the source metadata.

### Changed
- Total coverage: 150 models · 52 providers · 223 mappings.

## [1.11.0] - 2026-09-01

### Added
- **Granite 4.2 family** — IBM's Apache-2.0 Granite 4.2 language models: 3B, 8B, and 30B, with native reasoning, tool calling, code generation, multilingual dialog, and 128K native context. The 30B entry records IBM's long-context extension up to 512K tokens. Added DeepInfra mappings for all three and an OpenRouter mapping for Granite 4.2 8B.
- **Granite Speech 5.0 TurboCTC** — IBM's 470M-parameter automatic speech recognition model in commercial Apache-2.0 and non-commercial variants. Added canonical model entries only; Hugging Face did not list a hosted inference provider at the time of update.
- **Qwen 3.8 updates** — added `qwen3-8-flash`, `qwen3-8-27b`, `qwen3-8-2-4t-a95b`, and `qwen-flash-character`, including Alibaba Model Studio mappings and OpenRouter mappings where publicly listed. These cover QwenCloud's hosted Flash model, the open-weight 27B vision-language model, the open-weight Max-class 2.4T-A95B model, and the text-only character model.
- **Hy4 Preview** — Tencent Hunyuan's Apache-2.0 open-weight 770B/49B-active MoE flagship preview with ~1M context, tool calling, reasoning modes, and productivity/coding focus. Added an OpenRouter mapping at the published $0.834 / $2.501 per 1M-token pricing with cache-read pricing.
- **DeepSeek V4 Flash Vision Exp** — DeepSeek's experimental multimodal V4 Flash model with image input, tool use, Responses API support, and 1M context. Added a DeepSeek direct mapping using the published V4 Flash peak token pricing.

### Changed
- **Qwen 3.8 Max** Alibaba Model Studio limits updated to the current QwenCloud listing: 15K RPM and 2M TPM.
- Total coverage: 149 models · 52 providers · 222 mappings.

## [1.10.0] - 2026-08-27

### Added
- **GLM-5.3-Flash** — Z.ai's MIT-licensed, natively multimodal 320B sparse MoE model with 18B active parameters, hybrid linear/sparse attention, visual reasoning, and up to 1M tokens of context. Added the canonical model only: no public per-token API rate was available to create a source-backed provider mapping.
- **Qwen3.8-Flash-Next** — Alibaba's open-weight multimodal architecture preview with a 125B backbone, 6B active parameters, 51B N-gram embeddings, 262K native context, and extension to 1M with YaRN. Added the canonical checkpoint only: the announced $0.16 / $0.47 API pricing belongs to the separate production model `Qwen3.8-Flash`, whose API is still marked as coming soon.

## [1.9.0] - 2026-08-14

### Added
- **GLM-5.3** — Z.ai's (formerly Zhipu AI) coding and agentic upgrade to GLM-5.2, built on the same base model with all gains from extended post-training. Reports major benchmark jumps (e.g. Terminal-Bench 3.0 4.6% → 28.3%, DeepSWE v1.1 46.2% → 66.9%, SWE-Marathon v1.1 19.4% → 42.5%, CyberGym 77.2% → 84.5%), a 1M-token context route, and low/high/max reasoning effort levels. Added the canonical model only; no hosted provider mapping yet, as Z.ai has not published per-token API pricing (its standard rate card still lists GLM-5.2), the weights, model card, and license are pending ("coming soon" at launch).

## [1.8.0] - 2026-08-13

### Added
- **Gemini 3.7 Flash** — Google DeepMind's new workhorse Flash model, released three weeks after 3.6 Flash with substantial gains in coding, agentic tool use, web development, and knowledge work (e.g. FrontierCode 1.1 Main 43.6% vs 34.4%, DeepSWE v1.1 65.3% vs 49.0%). Added the canonical model plus `google` (Vertex AI) and `google-ai-studio` mappings at an introductory $0.75 / $3.75 per 1M tokens, half the original 3.6 Flash price.

## [1.7.0] - 2026-08-06

### Added
- **Grok 4.6** — xAI's new model building on Grok 4.5, focused on long-running agents and interactive/visual work. Matches GPT-5.6 Sol on the Artificial Analysis Intelligence Index (61). Added the canonical model plus `xai` and `openrouter` mappings at $2.00 / $6.00 per 1M tokens, matching the launch rate card.

## [1.6.0] - 2026-08-03

### Added
- **Qwen 3.8 Max** — Alibaba's flagship next-generation model: ~2.4T-parameter sparse MoE, 1M-token context window, natively multimodal (text, image, video, documents), thinking mode and function calling. Previewed 19 July 2026 at WAIC Shanghai, broadly available 3 August 2026. Added the canonical model plus an `alibaba-model-studio` mapping at $2.00 / $6.00 per 1M tokens with $0.25 per 1M cached input.

### Changed
- **GPT-5.6 Terra** pricing cut 20% — $2.50 / $15.00 → **$2.00 / $12.00** per 1M tokens (OpenAI price change, 30 July 2026).
- **GPT-5.6 Luna** pricing cut 80% — $1.00 / $6.00 → **$0.20 / $1.20** per 1M tokens (OpenAI price change, 30 July 2026).
- GPT-5.6 Sol pricing left unchanged, per OpenAI's announcement.

## [1.5.0] - 2026-07-25

### Added
- **Claude Opus 5** — Anthropic's new state-of-the-art model succeeding Opus 4.8, approaching Fable 5 intelligence at half the price. Added the canonical model plus an `anthropic` mapping at $5.00 / $25.00 per 1M tokens (input/output), matching the launch API pricing.
- **Motif 3 Beta** — South Korea's Motif Technologies' 314B-parameter sparse MoE (~13B active/token) with a native 256K context window and a fully in-house architecture. Open-weights, non-commercial research preview checkpoint. Added the canonical model only; no hosted provider mapping (self-hosted, no public rate card).

### Fixed
- **Claude Opus 4.8** pricing corrected from $15.00 / $75.00 to **$5.00 / $25.00** per 1M tokens (input/output), per Anthropic's Opus 5 announcement which states Opus 5 is priced "the same as Opus 4.8." Cache pricing updated to $6.25 write / $0.50 read.

## [1.4.0] - 2026-07-21

### Added
- **Gemini 3.6 Flash** — Google DeepMind's new workhorse Flash model with better coding, knowledge work, and multimodal performance and ~17% lower output token usage than 3.5 Flash. Added the canonical model plus `google` (Vertex AI) and `google-ai-studio` mappings at $1.50 / $7.50 per 1M tokens.
- **Gemini 3.5 Flash-Lite** — Google's fastest, most cost-effective 3.5-class model (~350 output tokens/s) for high-throughput agentic workflows. Added the canonical model plus `google` and `google-ai-studio` mappings at $0.30 / $2.50 per 1M tokens.
- **Gemini 3.5 Flash Cyber** — specialized cyber-focused model built on 3.5 Flash for finding and fixing vulnerabilities within Google's CodeMender agent. Added the canonical model only; it is a limited-access pilot available exclusively to governments and trusted partners with no public rate card, so no provider mapping was added.

## [1.3.3] - 2026-07-19

### Added
- **Kimi K3 on OpenRouter** — added an OpenRouter mapping for `kimi-k3` at $3 / $15 per 1M tokens (matches the Moonshot list price).

## [1.3.2] - 2026-07-15

### Fixed
- Corrected recent-model pricing to match official sources:
  - **GPT-5.6 Sol** $5 / $30, **Terra** $2.50 / $15, **Luna** $1 / $6 per 1M tokens (previously overstated); removed unverified cache-tier values.
  - **Gemini 3.5 Flash** $1.50 / $9 per 1M tokens (previously $0.50 / $3), and corrected its release date to 2026-05-19.
  - **Grok 4.5** output to $6 per 1M tokens (previously $10) with $0.50 cached input; corrected context window to 500K and release date to 2026-07-08.
  - **Muse Spark 1.1** $1.25 / $4.25 per 1M tokens (previously $4 / $20).
  - **Claude Sonnet 5** cache-write price to $2.50 per 1M tokens (introductory $2 / $10 input/output unchanged).

### Notes
- **Gemini 3.5 Pro** remains in limited preview with no official public pricing; its existing mapping values are provisional pending an official rate card.

## [1.3.1] - 2026-07-15

### Added
- **Kimi K3 mapping** — added `kimi-k3` on Moonshot AI's official OpenAI-compatible Kimi API.
- **Tinker provider and Inkling mapping** — added Thinking Machines Lab's Tinker provider and the `thinkingmachines/Inkling` mapping, including the published 64K context and token pricing. Tinker's OpenAI-compatible inference API is currently beta and intended for testing, evaluation, and internal workflows.

### Changed
- Updated the Moonshot AI API endpoint to the official `https://api.moonshot.ai/v1` base URL.
- Expanded Kimi K3 metadata with its official vision, video-input, and tool-calling capabilities.

### Fixed
- Corrected the Kimi K3 Moonshot pricing to the official $3 input / $15 output per 1M tokens, with $0.30 cache-hit input.

## [1.3.0] - 2026-07-15

### Added
- **Kimi K3** (Moonshot AI, China) — Moonshot's flagship model for agentic coding, knowledge work, and deep reasoning, with a 1M-token context window.
- **Inkling** (Thinking Machines Lab, US) — open-weights 975B-parameter MoE model (41B active) with 1M context and text, image, and audio input for agentic systems, coding assistants, chatbots, and RAG.

### Changed
- Total coverage: 127 models · 51 providers · 196 mappings

## [1.2.0] - 2026-07-09

### Added
- **GPT-5.6 series** (OpenAI, US) — three new tiers: **GPT-5.6 Sol** (flagship, max reasoning-effort setting and subagent-based ultra mode, 1M context), **GPT-5.6 Terra** (balanced, 1M context), and **GPT-5.6 Luna** (fast, low-cost, 400K context). Added OpenAI mappings for all three plus an OpenRouter mapping for Sol.
- **Muse Spark 1.1** (Meta, US) — updated Meta Superintelligence Labs flagship building on Muse Spark with stronger agentic reasoning, more reliable multi-agent orchestration, a 512K context window, and lower latency. Added Meta mapping ($4/$20 per 1M tokens).
- **Gemini 3.5 Pro** (Google, US) — rebuilt flagship Gemini with a 2M-token context window and Deep Think reasoning mode. Added Google Vertex AI mapping ($8/$24 per 1M tokens).
- **Gemini 3.5 Flash** (Google, US) — balanced Gemini 3.5 tier pairing Pro-line reasoning with Flash-line latency and cost, 1M context, full multimodality. Added Google Vertex AI mapping and Google AI Studio free-tier mapping.
- **Grok 4.5** (xAI, US) — xAI's strongest model to date for coding, agentic tasks, and knowledge work, 256K context. Added xAI and OpenRouter mappings ($2/$10 per 1M tokens).
- **Claude Sonnet 5** (Anthropic, US) — most capable Sonnet-class model with a 1M-token context window, adaptive thinking with selectable reasoning effort, and text/image/file inputs. Introductory pricing $2/$10 per 1M tokens (through 2026-08-31), then $3/$15. Added Anthropic mapping.

### Changed
- Total coverage: 125 models · 51 providers · 196 mappings

## [1.0.0] - 2026-06-24

First stable release of the OpenModels Registry. The schema, file layout, and validation rules are now considered stable.

### Added
- **Sakana Fugu** and **Sakana Fugu Ultra** (Sakana AI, Japan) — first **Japan (jp) representation**. Multi-agent orchestration models delivered as a single OpenAI-compatible API; Fugu is a language model trained to call a pool of specialist LLMs (and recursive instances of itself), handling selection, delegation, verification, and synthesis. Built on Sakana AI's TRINITY and Conductor research. Ultra is the higher-quality tier (reported 93.2 LiveCodeBench, 73.7 SWE-Bench Pro, 82.1 TerminalBench).
- **New provider: Sakana AI** (Japan) — OpenAI-compatible API for the Fugu family (ap-northeast-1, global)
- **2 new mappings** — Sakana Fugu ($2/$12 per 1M tokens) and Sakana Fugu Ultra ($5/$30 per 1M tokens) on Sakana

### Changed
- New country represented: Japan (JP)
- Total coverage: 117 models · 51 providers · 185 mappings

## [0.9.0] - 2026-06-19

### Added
- **GLM-5.2** (Z.ai / formerly Zhipu AI, China) — flagship open-weight coding model with a 1M-token context window. Mixture-of-Experts with 753B total / ~40B active parameters and two cost-balancing reasoning modes. Tops several coding benchmarks at a fraction of the cost of comparable proprietary models. MIT-licensed weights.
- **First India (in) representation** — four models from Sarvam AI:
  - **Sarvam-105B** — sovereign 105B MoE (~9B active) trained on 12T tokens across 22 Indian languages, 128 sparse experts with Multi-head Latent Attention, 128K context, custom low-fertility Indic tokenizer
  - **Sarvam-30B** — 30B MoE reasoning model (2.4B active) trained from scratch, optimized for real-time deployment, 128K context
  - **Sarvam-M** — 24B instruction-tuned derivative of Mistral-Small-3.1-24B, post-trained on English + 11 Indic languages, 131K context
  - **Sarvam-1** — compact 2B model for 10 Indic languages, edge-deployable, Apache 2.0
- **Command A+** (Cohere, US) — enterprise flagship building on Command A with stronger reasoning, agentic tool use, and multilingual performance; 256K context
- **New provider: Sarvam AI** (India) — OpenAI-compatible API for the Sarvam model family, hosted on India-based infrastructure (ap-south-1)
- **8 new mappings:**
  - GLM-5.2 on Zhipu ($0.60/$2.00 per 1M tokens)
  - GLM-5.2 on OpenRouter ($0.60/$2.00 per 1M tokens)
  - Sarvam-M on Sarvam ($0.50/$1.50 per 1M tokens) and OpenRouter ($0.25/$0.75 per 1M tokens)
  - Sarvam-105B, Sarvam-30B, and Sarvam-1 on Sarvam
  - Command A+ on Cohere ($2.50/$10.00 per 1M tokens)

### Changed
- New country represented: India (IN)
- Total coverage: 115 models · 50 providers · 183 mappings

## [0.8.8] - 2026-06-12

### Added
- **Kimi K2.7 Code** (Moonshot AI, China) — open-source, coding-focused model in the Kimi K2 family, built for reliable end-to-end programming over long contexts. 1-trillion-parameter model that cuts reasoning token usage ~30% vs K2.6 while improving coding and agent performance (+21.8% Kimi Code Bench v2, +11.0% Program Bench, +31.5% MLS Bench Lite). Modified MIT License, 1M context window.
- **3 new mappings:**
  - Kimi K2.7 Code on Moonshot ($1.00/$3.00 per 1M tokens)
  - Kimi K2.7 Code on Hugging Face Inference ($0.60/$2.40 per 1M tokens)
  - Kimi K2.7 Code on OpenRouter ($0.60/$2.40 per 1M tokens)

### Changed
- Total coverage: 109 models · 49 providers · 175 mappings

## [0.8.7] - 2026-06-12

### Added
- **Claude Fable 5** (Anthropic, US) — first publicly available Mythos-class model, exceeding any model Anthropic has previously made generally available. State-of-the-art on nearly all tested benchmarks with exceptional software engineering, knowledge work, vision, and scientific research; its lead grows on longer, more complex tasks. Ships with safeguards that route sensitive cybersecurity, biology, chemistry, and distillation queries to Opus 4.8. 300K context window.
- **Claude Mythos 5** (Anthropic, US) — the same underlying model as Fable 5 with safeguards lifted in some areas. Strongest cybersecurity capabilities of any model in the world. Access restricted to trusted cyberdefenders and infrastructure providers via Project Glasswing. 300K context window.
- **DiffusionGemma** (Google, US) — experimental diffusion-based member of the Gemma 4 open family. Denoises a canvas of placeholder tokens to generate up to 256 tokens in parallel rather than autoregressively, delivering ~4x throughput of similarly sized Gemma models on local hardware. MoE with 26B total / 3.8B active parameters, Apache 2.0, 256K context window.
- **3 new mappings:**
  - Claude Fable 5 on Anthropic ($15/$75 per 1M tokens, with cache pricing)
  - DiffusionGemma on Hugging Face Inference ($0.15/$0.15 per 1M tokens)
  - DiffusionGemma on Google AI Studio (free tier)

### Changed
- Total coverage: 108 models · 49 providers · 172 mappings

## [0.8.6] - 2026-06-04

### Added
- **Nemotron 3 Ultra** (NVIDIA, US) — flagship open 550B-parameter MoE model with 55B active parameters. Hybrid Mamba-Transformer architecture with LatentMoE routing, multi-token prediction, and NVFP4 precision. Built for frontier reasoning and orchestration in long-running agentic systems. 5x higher throughput and 30% lower cost-to-task-completion vs comparable open models. 1M+ context window (95% on Ruler@1M). Licensed under OpenMDW-1.1 (Linux Foundation).
- **4 new mappings:**
  - Nemotron 3 Ultra on NVIDIA NIM (free)
  - Nemotron 3 Ultra on DeepInfra ($0.40/$1.60 per 1M tokens)
  - Nemotron 3 Ultra on Together AI ($0.50/$1.50 per 1M tokens)
  - Nemotron 3 Ultra on OpenRouter ($0.40/$1.60 per 1M tokens)

### Changed
- Total coverage: 105 models · 49 providers · 169 mappings

## [0.8.5] - 2026-06-04

### Added
- **Gemma 4 12B** (Google, US) — encoder-free unified multimodal model with 12B parameters. Natively processes text, image, audio, and video without separate encoders. 256K context window, 140+ languages, native function calling. First medium-sized model capable of natively ingesting audio. Optimized for local deployment on 16GB GPUs.
- **3 new mappings:**
  - Gemma 4 12B on Google AI Studio (free tier)
  - Gemma 4 12B on Hugging Face Inference ($0.10/$0.10 per 1M tokens)
  - Gemma 4 12B on NVIDIA NIM (free)

### Changed
- Total coverage: 104 models · 49 providers · 165 mappings

## [0.8.3] - 2026-06-03

### Added
- **MiniMax M3** (MiniMax, China) — frontier open-weight model with 1M-token context window, native multimodality (text, image, video), and strong coding capabilities. Built on MiniMax Sparse Attention (MSA) architecture, achieving 59% on SWE-Bench Pro with 1/20 the cost of the previous generation at 1M tokens. First open-weight model to combine frontier-level coding, ultra-long context, and multimodal input in a single system.
- **3 new mappings:**
  - MiniMax M3 on MiniMax ($0.60/$2.40 per 1M tokens, with cache read pricing)
  - MiniMax M3 on SiliconFlow (same pricing with cache support)
  - MiniMax M3 on OpenRouter ($0.30/$1.20 per 1M tokens — promotional pricing)

## [0.8.2] - 2026-05-30

### Added
- **3 new Turkish models** — first Turkey (TR) representation in the registry:
  - **Kumru 7B** (VNGRS, Turkey) — decoder-only LLM pre-trained from scratch on 500 GB of Turkish corpora (300B tokens), custom Turkish tokenizer, outperforms larger multilingual models on the Cetvel benchmark
  - **Trendyol LLM 8B T1** (Trendyol, Turkey) — fine-tuned from Qwen3-8B on large-scale Turkish e-commerce data, 32K context, chain-of-thought reasoning in Turkish, Apache-2.0
  - **WiroAI Turkish LLM 9B** (WiroAI, Turkey) — fine-tuned from Gemma 2 9B on 500K+ Turkish instructions, adapted to Turkish culture and local context
- **New provider: Featherless** — serverless inference platform hosting 20,000+ open-source HuggingFace models with flat-rate subscription pricing, OpenAI-compatible API, global availability
- **7 new mappings:**
  - Kumru 7B on Hugging Face Inference and Featherless
  - Trendyol LLM 8B T1 on Hugging Face Inference and Featherless
  - WiroAI Turkish LLM 9B on Hugging Face Inference, Featherless, and Azure AI

## [0.8.1] - 2026-05-28

### Added
- **Claude Opus 4.8** (Anthropic, US) — Anthropic's latest flagship model building on Opus 4.7 with improvements across coding, agentic skills, reasoning, and knowledge work. Enhanced honesty, better tool use efficiency, and dynamic workflows support. 300K context.
- Mapping: Claude Opus 4.8 on Anthropic ($15/$75 per 1M tokens, with cache pricing)

## [0.8.0] - 2026-05-27

### Added
- 16 new provider-model mappings (total: 151)

### Changed
- `meta/muse-spark` mapping: regions updated from `us-east-1`, `us-west-2` to `global`
- `alibaba-model-studio` provider: added `ap-east-1` (Hong Kong) region

### Improved
- `validate_registry.py`: added referential integrity check — mapping `available_regions` must exist in the provider's declared regions
- `validate_registry.py`: `global` in provider regions acts as wildcard, allowing any region in mappings

## [0.7.9] - 2026-05-25

### Added
- **Ring-2.6-1T** (InclusionAI / Ant Group, China) — trillion-parameter MoE reasoning model with ~63B active params, hybrid linear + MLA attention, 128K context, adaptive reasoning-effort modes, MIT license
- **New provider: InclusionAI** — Ant Group's AI research lab with ZenMux inference platform (OpenAI-compatible API)

### Changed
- Total coverage: 98 models · 48 providers · 135 mappings

## [0.7.8] - 2026-05-25

### Added
- **9 new models:**
  - Jamba Large 1.7 (AI21 Labs, Israel) — hybrid SSM-Transformer MoE, 256K context, enterprise-grade
  - Yi-Lightning (01.AI, China) — MoE architecture, top Chatbot Arena in Chinese/Math/Code
  - Falcon-H1 (TII, UAE) — hybrid Mamba-Transformer, outperforms Llama/Qwen in 30-70B range
  - Falcon 3 10B (TII, UAE) — #1 on HuggingFace leaderboard under 13B params
  - Palmyra X5 (Writer, USA) — 1M context window, adaptive reasoning, enterprise agents
  - DBRX (Databricks, USA) — 132B MoE (36B active), open-source enterprise model
  - Snowflake Arctic (Snowflake, USA) — 480B MoE (17B active), Apache 2.0, SQL/code specialist
  - StableLM 2 12B (Stability AI, UK) — 12.1B decoder, 2T tokens multilingual training
  - Alloma 8B Instruct (Uzbek LLM Lab, Uzbekistan) — first Uzbek-optimized LLM with custom tokenizer
- **5 new providers:**
  - AI21 Labs — Jamba model family with hybrid SSM-Transformer architecture
  - Reka AI — multimodal models (text/image/video/audio) with Flash and Edge variants
  - Lambda — GPU cloud and managed inference API for open-source models
  - Snowflake Cortex AI — Arctic models integrated with Snowflake data platform
  - 01.AI — Yi model family with strong Chinese/multilingual capabilities
- New countries represented: Israel (IL), UAE (AE), Uzbekistan (UZ), UK (GB)

### Changed
- Total coverage: 97 models · 47 providers · 135 mappings

## [0.7.7] - 2026-05-24

### Added
- **Country of origin** field (`country`) added to all 88 models using ISO 3166-1 alpha-2 codes
- Countries represented: US, CN, FR, KR, AE, RU, KZ
- Model schema updated with optional `country` field

### Changed
- Total coverage: 88 models · 42 providers · 135 mappings

## [0.7.6] - 2026-05-23

### Added
- **Solar Pro 3** — Upstage's 102B MoE language model (12B active params) with 128K context. Optimized for Korean with English and Japanese support. Strong reasoning, structured output, and agentic workflows.
- **K2 Think** — LLM360/MBZUAI's 32B open-weights reasoning model (Apache 2.0). Trained with RL and verifiable rewards for math, science, and code. ~2000 tok/s on Cerebras WSE.
- New provider: **Upstage** — Korean AI company with OpenAI-compatible API
- Mappings: Solar Pro 3 on Upstage ($0.15/$0.60 per 1M tokens)
- Mappings: Solar Pro 3 on OpenRouter ($0.15/$0.60 per 1M tokens)
- Mappings: K2 Think on Cerebras ($0.60/$0.60 per 1M tokens)

### Changed
- Total coverage: 88 models · 42 providers · 136 mappings

## [0.7.5] - 2026-05-21

### Added
- **Qwen 3.7 Max** — Alibaba's flagship proprietary model for advanced agentic coding, complex reasoning, and long-horizon task execution. Ranked #13 in Arena AI Text, #7 in Math, #10 in Coding. Supports 1000+ tool integrations and 35-hour sustained autonomous operation.
- **Qwen 3.7 Plus** — Alibaba's multimodal variant optimized for vision understanding. Ranked #5 globally in Arena AI Vision leaderboard.
- Mappings: Qwen 3.7 Max on Alibaba Model Studio ($1.30/$7.80 per 1M tokens)
- Mappings: Qwen 3.7 Plus on Alibaba Model Studio ($0.80/$2.40 per 1M tokens)

### Changed
- Total coverage: 86 models · 41 providers · 133 mappings

## [0.7.4] - 2026-05-19

### Added
- **Gemini 3 Flash** — Google's balanced model combining Gemini 3 Pro reasoning with Flash-line latency and cost efficiency. 1M context, configurable thinking levels, streaming function calling.
- **Gemini 3.1 Flash-Lite** — Google's most cost-efficient model optimized for high-volume, low-latency tasks. 2.5x faster TTFT vs Gemini 2.5 Flash, 1M context, full multimodal support.
- Mappings: Gemini 3 Flash on Google Vertex AI and Google AI Studio ($0.50/$3.00 per 1M tokens)
- Mappings: Gemini 3.1 Flash-Lite on Google Vertex AI and Google AI Studio ($0.25/$1.50 per 1M tokens)

### Changed
- Total coverage: 84 models · 41 providers · 131 mappings

## [0.7.3] - 2026-05-12

### Added
- **MiniCPM-V 4.6** — OpenBMB's ultra-efficient 1B multimodal model (vision + video), edge-deployable, 256K context
- **Aya Expanse 32B** — Cohere For AI's 32B multilingual model, 23 languages, 8K context
- **Tiny Aya** — Cohere For AI's compact 3.35B multilingual model, 70+ languages, edge-optimized

### Changed
- Total coverage: 82 models · 41 providers · 127 mappings

## [0.7.2] - 2026-05-12

### Added
- **Hy3 Preview** — Tencent's 295B MoE / 21B active, fast+slow thinking, 256K context, open-weight
- **Laguna M.1** — Poolside AI's 225B MoE / 23B active, agentic coding flagship, 128K context
- Mappings: Hy3 Preview on SiliconFlow and OpenRouter, Laguna M.1 on OpenRouter

### Changed
- Total coverage: 79 models · 41 providers · 126 mappings

## [0.7.1] - 2026-05-12

### Added
- **4 new models:**
  - MiMo-V2.5-Pro (Xiaomi's 1.02T MoE flagship with 1M context, MIT license)
  - Granite 4.1 8B (IBM's dense 8B model, 131K context, Apache 2.0)
  - Granite 4.1 30B (IBM's dense 30B model, 512K context, Apache 2.0)
  - Cotype Nano (MTS AI's lightweight 1.5B model for Russian/English, Apache 2.0)
- **2 new providers:**
  - Xiaomi MiMo (OpenAI-compatible API for MiMo model family)
  - IBM watsonx.ai (enterprise AI platform with Granite models)
- **5 new mappings:**
  - MiMo-V2.5-Pro on OpenRouter ($1/$3 per 1M tokens)
  - MiMo-V2.5-Pro on Xiaomi direct API
  - Granite 4.1 8B on OpenRouter ($0.05/$0.10 per 1M tokens)
  - Granite 4.1 8B on IBM watsonx
  - Granite 4.1 30B on IBM watsonx
- **Vendor logo mappings** for IBM, Xiaomi MiMo, MTS AI (Cotype), GigaChat, Yandex, ISSAI (KazLLM)
- **Provider logo aliases** for IBM watsonx, NLP Cloud, Xiaomi, Yandex Cloud

### Changed
- Total coverage: 77 models · 41 providers · 123 mappings

## [0.7.0] - 2026-05-11

### Added
- **9 new providers** — Amazon Bedrock, Azure AI, Replicate, Anyscale, SiliconFlow, Hugging Face Inference, Perplexity, Yandex Cloud, Sber
- **11 new models:**
  - GPT-5.5 (OpenAI's most capable model for complex real-world work)
  - Muse Spark (Meta Superintelligence Labs' first model with agentic capabilities)
  - Codestral (Mistral's specialized code generation model)
  - Qwen 3.6 35B-A3B, Qwen 3.6 27B, Qwen 3.6 Plus (Alibaba's latest generation)
  - YandexGPT 5 Lite (Yandex's 8B open-weight model for Russian/English)
  - GigaChat 3.1 Ultra, GigaChat 3.1 Lightning (Sber's MoE models)
  - ISSAI KazLLM 1.0 70B (Kazakh language model from Nazarbayev University)
  - AlemLLM (Kazakhstan's 247B MoE flagship from Astana Hub)
- **27 new mappings** expanding coverage of existing models across new providers (Amazon Bedrock, Azure AI, SiliconFlow, Hugging Face, Replicate, Anyscale, Perplexity, Fireworks, Groq)

### Changed
- Total coverage: 70+ models · 37+ providers · 130+ mappings
- Registry version bumped to 0.7.0

## [0.6.0] - 2026-05-11

### Added
- **Registry expanded to 50+ models** — added Llama family (3.1 8B, 3.2 3B/11B/90B, 3.3 70B, 4 Scout, 4 Maverick), Gemma 3 (1B/4B/12B/27B), Gemma 4 (E2B/E4B/26B/31B), Qwen3 (32B, 235B, Coder), QwQ-32B, Mistral Small 3.1, Phi-4, Phi-4 Mini, Whisper (audio modality), GPT-OSS (120B, 20B)
- **Registry expanded to 26+ providers** — added SambaNova, Scaleway, Nebius, Hyperbolic, Fireworks, Baseten, Novita, NLP Cloud, Alibaba Model Studio, Modal, Inference.net with verified API endpoints
- **100+ provider-model mappings** with pricing data for all new providers
- Whisper model definition with audio modality support

### Changed
- Total coverage: 50+ models · 26+ providers · 100+ mappings

## [0.4.0] - 2026-05-09

### Added
- **44 model definitions** covering all major LLM families as of May 2026:
  - OpenAI: GPT-4, GPT-5, GPT-5.4, GPT-5.4 Mini, GPT-5.5, GPT-5.5 Pro, GPT-OSS 20B, GPT-OSS 120B
  - Anthropic: Claude 3 Opus, Claude Haiku 4.5, Claude Sonnet 4.5, Claude Sonnet 4.6, Claude Opus 4.6, Claude Opus 4.7
  - Google: Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 3.1 Pro, Gemma 4 31B
  - xAI: Grok 4, Grok 4.1 Fast, Grok 4.20, Grok 4.3
  - DeepSeek: DeepSeek V3, DeepSeek R1, DeepSeek V4, DeepSeek V4 Pro, DeepSeek V4 Flash
  - Meta: Llama 3.3 70B, Llama 4 Scout, Llama 4 Maverick
  - Mistral: Mistral Medium 3.5, Mistral Large 3, Mistral Small 4, Devstral 2
  - NVIDIA: Nemotron 3 Super 120B, Nemotron Nano 9B
  - Moonshot: Kimi K2.6
  - Cohere: Command A, Command R7B
  - Alibaba: Qwen3 Coder, Qwen 3.6
  - Zhipu: GLM-4.7, GLM-5.1
  - MiniMax: M2.7
- **19 provider definitions** with verified API endpoints and auth types:
  - Anthropic, Cerebras, Cloudflare Workers AI, Cohere, Deep Infra, DeepSeek, Google AI Studio, Google (Vertex AI), Groq, Meta, MiniMax, Mistral, Moonshot, NVIDIA NIM, OpenAI, OpenRouter, Together AI, xAI, Zhipu AI
- **72 provider-model mappings** with pricing sourced from official documentation
- NVIDIA NIM free endpoint mappings for open-weight models
- Deep Infra serverless inference mappings with competitive pricing
- Pricing data verified against official sources (OpenAI, Anthropic, xAI, Mistral, Google, DeepSeek, NVIDIA docs)

### Changed
- Registry schema version bumped to 0.4.0
- Updated GPT-4 and Claude 3 Opus `updated_at` timestamps

## [0.3.0] - 2026-05-09

### Changed
- Registry schema version bumped to 0.3.0 in sync with platform release

## [0.2.0] - 2026-05-08

### Fixed
- CI workflow now correctly captures validation script exit code (was always 0 due to pipe)

### Added
- Initial registry structure with models, providers, and mappings directories
- JSON Schema definitions for model, provider, and mapping validation
- Python validation script with schema, duplicate ID, and referential integrity checks
- GitHub Actions workflow for automated PR validation with comment reporting
- Extended pricing model support (cache, image, audio, reasoning, search grounding)
- Example mapping file demonstrating extensible pricing dimensions
- VERSION file for tracking registry schema version
- CHANGELOG.md for documenting changes

## [0.1.0] - 2025-01-01

### Added
- Initial project setup
- Base JSON schemas (model.schema.json, provider.schema.json, mapping.schema.json)

[Unreleased]: https://github.com/openmodelsrun/openmodels/compare/v1.31.0...main
[1.31.0]: https://github.com/openmodelsrun/openmodels/compare/v1.30.0...v1.31.0
[1.30.0]: https://github.com/openmodelsrun/openmodels/compare/v1.29.0...v1.30.0
[1.29.0]: https://github.com/openmodelsrun/openmodels/compare/v1.28.0...v1.29.0
[1.28.0]: https://github.com/openmodelsrun/openmodels/releases/tag/v1.28.0
[1.2.0]: https://github.com/openmodelsrun/openmodels/compare/v1.0.0...v1.2.0
[1.0.0]: https://github.com/openmodelsrun/openmodels/compare/v0.9.0...v1.0.0
[0.9.0]: https://github.com/openmodelsrun/openmodels/compare/v0.8.8...v0.9.0
[0.8.8]: https://github.com/openmodelsrun/openmodels/compare/v0.8.7...v0.8.8
[0.8.0]: https://github.com/openmodelsrun/openmodels/tree/v0.8.0
[0.7.8]: https://github.com/openmodelsrun/openmodels/compare/v0.7.7...v0.7.8
[0.7.7]: https://github.com/openmodelsrun/openmodels/compare/v0.7.6...v0.7.7
[0.7.6]: https://github.com/openmodelsrun/openmodels/compare/v0.7.5...v0.7.6
[0.7.5]: https://github.com/openmodelsrun/openmodels/compare/v0.7.4...v0.7.5
[0.7.4]: https://github.com/openmodelsrun/openmodels/compare/v0.7.3...v0.7.4
[0.7.3]: https://github.com/openmodelsrun/openmodels/compare/v0.7.2...v0.7.3
[0.7.2]: https://github.com/openmodelsrun/openmodels/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/openmodelsrun/openmodels/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/openmodelsrun/openmodels/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/openmodelsrun/openmodels/compare/v0.4.0...v0.6.0
[0.4.0]: https://github.com/openmodelsrun/openmodels/tree/v0.4.0
[0.2.0]: https://github.com/openmodelsrun/openmodels/tree/v0.2.0
