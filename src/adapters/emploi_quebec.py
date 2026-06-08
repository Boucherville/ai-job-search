import time
import hashlib
from typing import List, Dict, Optional
import requests
from bs4 import BeautifulSoup

ADAPTER_NAME = "emploi_quebec"


class Offer(dict):
    pass


class EmploiQuebecAdapter:
    def __init__(self, user_agent: str = "ai-job-search-bot/0.1", rate_limit: float = 1.0, no_network: bool = False):
        self.headers = {"User-Agent": user_agent}
        self.rate_limit = rate_limit
        self.no_network = no_network
        self.last_request = 0.0

    def _throttle(self):
        elapsed = time.time() - self.last_request
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)

    def _fetch(self, url: str) -> str:
        if self.no_network:
            raise RuntimeError("No-network mode: network calls disabled for tests")
        self._throttle()
        resp = requests.get(url, headers=self.headers, timeout=10)
        self.last_request = time.time()
        resp.raise_for_status()
        return resp.text

    def search(self, query: str, location: Optional[str] = None, page: int = 1, language: Optional[str] = None) -> List[Offer]:
        # NOTE: Example search URL; replace with real Emploi-Québec endpoint when implementing
        base = f"https://www.emploiquebec.gouv.qc.ca/recherche?text={requests.utils.quote(query)}&page={page}"
        if location:
            base += f"&location={requests.utils.quote(location)}"
        html = self._fetch(base)
        return self._parse_listing(html, base)

    def fetch_item(self, url: str) -> Offer:
        html = self._fetch(url)
        return self.parse_item(html, url)

    def _parse_listing(self, html: str, base_url: str) -> List[Offer]:
        soup = BeautifulSoup(html, "html.parser")
        items = []
        for link in soup.select("a.job-link")[:20]:  # selector is placeholder
            href = link.get('href')
            if not href:
                continue
            url = requests.compat.urljoin(base_url, href)
            try:
                offer = self.fetch_item(url)
                items.append(offer)
            except Exception as e:
                print({"adapter": ADAPTER_NAME, "action": "parse-listing-item", "url": url, "error": str(e)})
        return items

    def parse_item(self, html: str, url: str) -> Offer:
        soup = BeautifulSoup(html, "html.parser")
        title_el = soup.select_one("h1") or soup.select_one(".job-title")
        title = title_el.get_text(strip=True) if title_el else ""
        company_el = soup.select_one(".company") or soup.select_one(".employer")
        company = company_el.get_text(strip=True) if company_el else ""
        description_el = soup.select_one(".job-description")
        description = description_el.get_text(separator="\n", strip=True) if description_el else ""
        language = "fr" if any(ch in description for ch in ['é', 'à', 'è', 'ç']) else "en"
        offer = {
            "id": hashlib.sha256(url.encode('utf-8')).hexdigest()[:16],
            "title": title,
            "company": company,
            "location": {"city": "", "region": "QC", "country": "CA"},
            "language": language,
            "posted_date": None,
            "description": description,
            "requirements": "",
            "employment_type": "other",
            "salary": {"raw": "", "min": None, "max": None, "currency": "CAD"},
            "url": url,
            "raw_html": html,
            "source": ADAPTER_NAME,
            "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        return Offer(offer)

    def normalize_offer(self, raw: Dict) -> Offer:
        # implement normalizations (dates, salary parsing, location mapping)
        return Offer(raw)

    def health_check(self) -> Dict:
        return {"adapter": ADAPTER_NAME, "ok": True, "last_request_ms": 0}
