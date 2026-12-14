# BD AI Atlas

**Free AI APIs usable from Bangladesh — with verified limits, exact models, Bangla support and credit-card requirements.**

Most "free AI API" lists copy each other, hide the limits, and never say whether a developer in Bangladesh can actually sign up, whether a card is required, or whether Bangla is supported. BD AI Atlas fixes that: every entry is checked against the provider's official pricing/docs page, dated, and honest about what is *not documented*.

## Quick start

```bash
git clone https://github.com/kabi9821/bd-ai-atlas.git
cd bd-ai-atlas
PYTHONPATH=src python3 -m bd_ai_atlas.cli --bangla
PYTHONPATH=src python3 -m bd_ai_atlas.cli --no-card --category llm
PYTHONPATH=src python3 -m bd_ai_atlas.cli whisper
PYTHONPATH=src python3 -m bd_ai_atlas.cli --json > providers.json
```

## What each entry tells you

- Exact free allowance (credits, tokens, requests/day) and expiry
- Which models the free tier can actually call
- Bangla language support: yes / no / not documented
- Credit card required: yes / no / not documented
- Official source URL and the date it was verified

## Rules of this dataset

1. Official sources only. Community claims are never listed as fact.
2. If eligibility, card or Bangla support is not documented, we say so — never guess.
3. No API keys, no bypasses, no fake "unlimited" claims. Limitations are stated plainly.
4. Entries are re-verified and dated; stale entries get flagged, not silently kept.

## Data

The dataset lives in [`data/providers.json`](data/providers.json) — use it in your own tools, dashboards or bots.

## Contributing

Found a free AI API usable from Bangladesh, or a limit that changed? Open an issue or PR with the **official** source link. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

---

## বাংলা

বাংলাদেশ থেকে ব্যবহার করা যায় এমন ফ্রি AI API-র যাচাই করা তালিকা — কোনটায় কত credit, কোন মডেল চলবে, Bangla support আছে কিনা, কার্ড লাগবে কিনা, সব অফিসিয়াল সোর্স ধরে তারিখসহ লেখা। যেটা জানা নেই, সেটা "not documented" বলেই লেখা হয়, অনুমান করা হয় না।
