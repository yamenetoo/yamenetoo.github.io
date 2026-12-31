# yamenetoo.github.io

Personal website of **Mohamad Yamen Al-Mohamad** (محمد يامن المحمد), Department of Statistics, University of Tabriz.

**Live site:** https://yamenetoo.github.io

## What is on the site

- A short profile with links to [GitHub](https://github.com/yamenetoo), [Google Scholar](https://scholar.google.com/citations?user=un_6SQwAAAAJ&hl=en) and [ORCID](https://orcid.org/0009-0009-1665-7203)
- Research areas: statistics, deep learning and remote sensing
- A searchable index of public repositories, filterable by topic and language

## Structure

The site is a multi-page static portfolio served by GitHub Pages with no build step. Research divisions and project guides have independent routes; sitemap.xml enumerates the public content pages.

| File | Purpose |
|---|---|
| `index.html` | Academic profile, publications and searchable project index |
| `research/`, `projects/` | Research divisions, projects, methods and examples |
| `assets/` | Shared styles, scripts, images and bibliography |
| `cv/`, `services/`, `collaboration/` | Academic CV and collaboration information |
| `sitemap.xml`, `robots.txt`, `404.html` | Search discovery and custom error page |
| `scripts/quality-*.py`, `scripts/quality-browser.mjs` | Website Quality Guard checks |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

## Preview locally

```bash
git clone https://github.com/yamenetoo/yamenetoo.github.io.git
cd yamenetoo.github.io
python -m http.server 8000
```

Open http://localhost:8000. Check mobile layout, keyboard navigation, theme switching and repository links before publishing. The repository star counts are stored manually and may become stale.

## Updating the repository list

The repository cards are generated from the `REPOS` array inside the `<script>` block of `index.html`. Each entry has:

| Key | Meaning |
|---|---|
| `n` | Repository name on GitHub |
| `t` | Topic tags, e.g. `['Statistics','Deep learning']` |
| `l` | Main language |
| `s` | Star count |
| `d` | Short description |
| `f` | `1` to pin the repository at the top |

Edit an entry, commit and push to `main`; GitHub Pages republishes the site within a minute or two.

## Contact

yamenmohamad@tabrizu.ac.ir

## Featured research software

- [annstat](https://github.com/yamenetoo/Artificial-Neural-Network-Analysis-Using-Statistical-Approaches) — statistical analysis of neural networks.
- [fuzzysample](https://github.com/yamenetoo/fuzzysample) — fuzzy numbers, simulation and statistical inference.
- [xgamma](https://github.com/yamenetoo/xgamma) — probability distributions in Python and R.
- [supgrow](https://github.com/yamenetoo/sup-score-growth) and [SeqGrow](https://github.com/yamenetoo/seqgrow) — statistical neural network growth.

Browse the [live research portfolio](https://yamenetoo.github.io/) or the [GitHub profile](https://github.com/yamenetoo) to find further research code.

## Website Quality Guard

[![Website Quality Guard](https://github.com/yamenetoo/yamenetoo.github.io/actions/workflows/website-quality.yml/badge.svg)](https://github.com/yamenetoo/yamenetoo.github.io/actions/workflows/website-quality.yml)

Every push to main and pull request runs static checks, external links and DOI resolution, registry version lookup, three Chromium viewport checks per page, axe WCAG checks, and mobile/desktop Lighthouse reports for all content pages. The custom 404 page is tested with a real HTTP 404 response in the local preview. Reports are available under the run's Artifacts and job summaries. External throttling or network failures are warnings, not verified successes. Lighthouse scores are lab measurements, not real-user metrics. The audit runs on a local preview of the exact commit; it does not assert the public deployment is already updated. Errors fail CI; warnings are retained in reports. No site design files are modified by the audit.

## Website languages

English remains the canonical source content. Localized HTML overviews are available at [العربية](/ar/), [فارسی](/fa/), [Русский](/ru/) for the home page, academic CV, consulting, collaboration and eight research divisions. Arabic and Persian use RTL layout. Article titles, bibliography, code, package identifiers and untranslated technical project descriptions remain in their original language. Detailed project guides are currently English-only; language links on those guides lead to the corresponding localized catalogue. Localized pages are listed in sitemap.xml and contain reciprocal hreflang links. Update translated pages when the English source changes.

## Multilingual technical catalogue (expanded)

All 44 catalogue descriptions have editorial Arabic, Persian and Russian translations. Eight technical source routes (24 translations) were translated directly, including DeepDistG, shapenovelty, GNC-PFSQR and AdditiveFuzzy. Three research guides include additional suggested reproducibility/validation protocols (not experimental findings).

The [Translate technical project pages](https://github.com/yamenetoo/yamenetoo.github.io/actions/workflows/translate-projects.yml) workflow generates the remaining project pages and completes research division labels locally with [M2M100](https://huggingface.co/facebook/m2m100_418M) and CTranslate2, no paid inference service or API key. It checks numeric tokens, acronyms, formula symbols, preserves code, and flags uncertain segments in the output reports. Automated output is explicitly marked as machine translation. The workflow writes a review branch, not main; a human should verify scientific terminology and merge after checking the artifacts and Website Quality Guard. Existing editorial translations are not machine-retranslated. English remains the original reference.

To refresh generated technical pages after editing the English source, use **Run workflow** in Translate technical project pages. Quality Guard automatically sizes its browser matrix from the number of HTML files.

## Full technical catalogue published

All 182 original technical project pages now have Arabic, Persian and Russian routes. The generated translations from run 52403076937 are integrated with the latest English and localized home pages, including localized project links. Machine translations remain explicitly marked for terminology review, with reports under translations/reports. No new experimental results are claimed.

## Editorial research edition

The authored lessons under translations/editorial cover 44 distinct project overviews in English, Persian and Russian; existing authored Arabic guides are retained. The renderer adds mathematical explanations, worked examples, reproducibility guidance, source code excerpts and source documentation. Teaching calculations are not new experimental findings. Detailed technical chapters may retain explicitly identified English source material; remaining machine-translated chapters are marked for review. The editorial content guard detects repeated text, corrupted metadata and missing authored roots, not scientific originality or proof correctness. The build produces a separate review branch; merge only after inspecting reports. Translation refresh is manual and preserves pages marked authored. 
