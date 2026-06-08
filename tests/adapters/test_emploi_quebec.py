import os
import pathlib
from src.adapters.emploi_quebec import EmploiQuebecAdapter


def load_fixture(name: str) -> str:
    p = pathlib.Path(__file__).parent.parent / 'fixtures' / 'emploi_quebec' / name
    return p.read_text(encoding='utf-8')


def test_parse_item_fr_fixture():
    html = load_fixture('offer_12345.html')
    adapter = EmploiQuebecAdapter(no_network=True)
    offer = adapter.parse_item(html, url='https://example.test/12345')
    assert 'Développeur' in offer['title'] or 'Développeur' in offer['description']
    assert offer['company'] == 'ACME Québec Inc.'
    assert offer['language'] == 'fr'
