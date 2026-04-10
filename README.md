# 💸 PromptCost — LLM Cost Comparator

**Paste a prompt. See what it costs across every major LLM. Stop overpaying for AI.**

PromptCost is a local dashboard that takes any prompt and compares the cost across 11 leading LLMs — Claude, GPT-4o, Gemini, Llama, Mistral, DeepSeek, and more. See cost per call, monthly cost at your volume, quality scores, and quality-per-dollar insights.

No API keys. No external calls. Pure local calculation.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38+-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Problem

You're building an AI feature. You picked GPT-4 because it was familiar. Six months later, your bill is $4,000/month and you have no idea if a cheaper model would have worked just as well.

The pricing pages of every LLM provider use different units — per 1K tokens, per 1M tokens, with input/output split — making manual comparison painful. There's no tool where you paste a prompt and see *"this exact prompt costs $X on Claude, $Y on GPT-4, $Z on Gemini."*

## What PromptCost Generates

For any prompt + expected output length + monthly volume:

- **Cheapest option** with savings vs. the most expensive
- **Full comparison table** — 11 models with cost per call, monthly cost, quality score, context window, and speed
- **Quality bars** to compare model output quality at a glance
- **Insights:**
  - Best quality-per-dollar pick
  - Premium pick (highest quality regardless of cost)
  - Annual savings if you switch
  - Quality-vs-cost trade-off analysis

## Models Compared

| Provider | Models |
|----------|--------|
| **Anthropic** | Claude Opus 4.6, Sonnet 4.6, Haiku 4.5 |
| **OpenAI** | GPT-4o, GPT-4o mini, o1 |
| **Google** | Gemini 2.0 Pro, Gemini 2.0 Flash |
| **Meta** | Llama 3.3 70B |
| **Mistral** | Mistral Large 2 |
| **DeepSeek** | DeepSeek V3 |

## Quick Start

```bash
git clone https://github.com/BhavyaSheth3294/PromptCost.git
cd PromptCost
pip install -r requirements.txt
streamlit run app.py
```

That's it. Opens at `http://localhost:8501`.

## How It Works

1. You paste a prompt → app estimates input tokens (~4 chars per token)
2. You set expected output length and monthly call volume
3. App calculates cost across all models using the latest API pricing
4. Sorts by cost, highlights the cheapest, and surfaces insights

All calculations are local. Nothing leaves your machine.

## Pricing Disclaimer

Pricing data is current as of **April 2026** based on publicly listed API rates from each provider. Always verify current pricing on each provider's official pricing page before making decisions. Quality scores are aggregated from public benchmarks (MMLU, HumanEval, MT-Bench) as a directional reference, not a guarantee.

## V2 Roadmap

- [ ] **Live API testing** — actually run the prompt through each model and measure real latency + output quality
- [ ] **Batch comparison** — upload a CSV of prompts and see total cost
- [ ] **Cost forecasting** — project costs based on growth trajectory
- [ ] **Self-hosting calculator** — compare against running Llama on your own GPUs
- [ ] **Token analyzer** — show which parts of your prompt eat the most tokens

## License

MIT — fork it, ship it, save money.

---

*Built by Bhavya Sheth — product manager, builder, mentor.*
*Project 4 of a series shipping one AI product every other day.*
