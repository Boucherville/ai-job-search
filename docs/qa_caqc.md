# PoC Québec (CA-QC) runbook

Steps to run the PoC locally:

1. Create a Python environment and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Run the adapter unit test (offline fixtures):

```bash
pytest tests/adapters/test_emploi_quebec.py -q
```

3. Integrate adapter into the job-scraper orchestrator by loading `src.adapters.emploi_quebec` via `src.adapters` loader.

Notes:
- The adapter is a PoC and uses placeholder selectors for listing pages. Replace selectors with real ones when wiring to live Emploi-Québec pages.
- Respect `robots.txt` and local legal constraints when scraping production sites.
