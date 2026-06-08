# Search Queries for Job Scraper

<!-- SETUP: Role titles, skills, and query categories are personalized by running /setup -->

## Search Sites

### Primary — Montréal / Québec / Canada

- **linkedin.com/jobs** — principal réseau pro, très actif pour la tech à Montréal
- **indeed.ca** — plus grande agrégation d'offres au Canada (EN + FR)
- **jobillico.com** — portail québécois majeur, offres FR/EN, fort en tech et ingénierie
- **jobboom.com** — portail québécois, fort en tech, finance, ingénierie
- **ca.glassdoor.com** — offres + avis entreprises, utile pour évaluer la culture
- **emploiquebec.gouv.qc.ca** — portail officiel du gouvernement du Québec

### Secondary — Secteurs spécialisés

- **espace.ca** — postes en TI et technologies à Montréal
- **technojobs.ca** — rôles techniques Canada
- **workopolis.com** — marché canadien général
- **monster.ca** — couverture nationale

### Company career pages (via Google)

- Recherches `site:<company>.com/careers Montréal` pour les employeurs cibles

---

## Query Categories

<!-- SETUP: Replace [PLACEHOLDERS] with your actual role titles and skills after running /setup -->
<!-- Each query exists in both French and English — run both for full market coverage -->

### Priority 1: [YOUR_PRIMARY_ROLE_TYPE]

Correspond à votre direction de carrière principale.

```
site:linkedin.com/jobs "[YOUR_PRIMARY_JOB_TITLE]" Montreal
site:linkedin.com/jobs "[YOUR_PRIMARY_JOB_TITLE]" Montréal
site:indeed.ca "[YOUR_PRIMARY_JOB_TITLE]" Montréal Québec
site:jobillico.com "[YOUR_PRIMARY_JOB_TITLE]" Montréal
site:jobboom.com "[YOUR_KEY_SKILL]" Montréal
```

### Priority 2: [YOUR_DOMAIN_EXPERTISE]

Correspond à votre expertise de domaine.

```
site:linkedin.com/jobs [YOUR_DOMAIN_KEYWORD_1] Montreal Canada
site:indeed.ca [YOUR_DOMAIN_KEYWORD_1] Montréal
site:indeed.ca [YOUR_DOMAIN_KEYWORD_2] Québec
site:jobillico.com [YOUR_DOMAIN_KEYWORD_1]
```

### Priority 3: [YOUR_ADJACENT_ROLE_TYPE]

Rôles adjacents vers lesquels vous pourriez pivoter.

```
site:linkedin.com/jobs "[YOUR_ADJACENT_TITLE_1]" Montreal
site:indeed.ca "[YOUR_ADJACENT_TITLE_2]" Montréal
site:jobillico.com "[YOUR_ADJACENT_TITLE_1]" [YOUR_KEY_SKILL]
```

### Priority 4: Filet large — technique / conseil

```
site:linkedin.com/jobs "[YOUR_KEY_SKILL]" developer Montreal
site:indeed.ca "consultant technique" [YOUR_DOMAIN] Montréal
site:jobboom.com [YOUR_KEY_SKILL] Montréal
```

---

## Location Filter

Évaluer la localisation de chaque offre par rapport au domicile. Niveaux d'acceptabilité :

| Niveau | Zones |
|--------|-------|
| **Idéal** | Montréal (île), arrondissements centraux, télétravail partiel ou complet |
| **Acceptable** | Laval, Longueuil, Rive-Sud, Rive-Nord (Brossard, Saint-Bruno, Terrebonne) |
| **Limite** | Couronne nord/sud éloignée (~60+ min en transports) |
| **Trop loin** | Québec, Ottawa, Toronto sans relocalisation |
| **Relocalisation requise** | REFUS automatique (deal-breaker) |

**Langues :** Les offres peuvent être en français, en anglais, ou bilingues. Ne pas filtrer par langue — le CV est toujours en anglais, la lettre de motivation suit la langue de l'offre.

---

## Date Filter

N'inclure que les offres publiées dans les **14 derniers jours**, ou dont la date limite n'est pas encore passée. Si la date de publication est inconnue, inclure l'offre en la marquant « date inconnue ».

---

## Adapting Queries

Si l'utilisateur précise un domaine de recherche (ex. `/scrape data science`), utiliser les requêtes de la catégorie correspondante et générer 2-3 requêtes supplémentaires ciblées. Toujours lancer les variantes FR et EN pour maximiser la couverture du marché montréalais.
