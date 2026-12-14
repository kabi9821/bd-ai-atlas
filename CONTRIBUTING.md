# Contributing

Thanks for helping Bangladeshi developers find usable free AI APIs.

## Adding or updating a provider

1. Edit `data/providers.json`.
2. Every claim needs an **official** source URL (pricing/docs page). Blogs and social posts are not proof.
3. Set `verified` to the date you checked the official page (YYYY-MM-DD).
4. If Bangla support or card requirement is not on an official page, use `null` — never guess.
5. Never add API keys, referral codes, or bypass instructions.
6. Run `pytest -q` before opening the PR.

## Reporting a stale entry

Open an issue with the provider name, what changed, and the official link showing it.
